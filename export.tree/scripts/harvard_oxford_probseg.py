"""Write a Harvard-Oxford probabilistic atlas of tpl-MNI152NLin6Asym from FSL's 4D image.

FSL distributes each Harvard-Oxford atlas as a 4D image of probabilities in percent (0 to 100),
one volume per label, in the order of its XML description (volume k is the label of index k
there, and of index k + 1 in TemplateFlow's tables). Its grids are this template's res-1 (1 mm)
and res-2 (2 mm) grids in LAS order. The files of May 2019 were damaged when sanitize.py ran
twice over them: HOCPA and HOCPAL held only zeros, HOSPA held the probabilities times 0.01.

This script reorders the voxels to RAS (an exact reversal of the x axis, no interpolation),
divides by 100 and stores round(x / slope) as int16, with scl_slope = max(x[x > 0]) / 32767 and
scl_inter 0: the file reads as the probabilities within half a step (at most 1.6e-5). It stops
if the reordered grid is not the grid of the file it replaces, or if the volume count differs.

Sources (sha256 checked):
  HOCPA  HarvardOxford-cort-prob-{1,2}mm.nii.gz  FSL data_atlases 2103.0
  HOSPA  HarvardOxford-sub-prob-{1,2}mm.nii.gz   FSL data_atlases 2103.0
         https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/tree/2103.0/HarvardOxford
  HOCPAL HarvardOxford-cortl-prob-{1,2}mm.nii.gz https://www.nitrc.org/frs/download.php/9902/
         HarvardOxford.tgz (data/atlases/HarvardOxford/; FSL 5's lateralized atlas, which FSL's
         git repository does not hold)

Usage: python harvard_oxford_probseg.py FSL_FILE TEMPLATE_FILE
"""

import hashlib
import sys
from pathlib import Path

import nibabel as nb
import numpy as np

SHA256 = {
    'HarvardOxford-cort-prob-1mm.nii.gz': '436f8102caeae2488946be092387faf0672b15ed7e09691ff0c9fff4901bcd4c',
    'HarvardOxford-cort-prob-2mm.nii.gz': 'af50597837d6eb6d8116f51505f62368ef81835806ba90b1669f328780ad689f',
    'HarvardOxford-sub-prob-1mm.nii.gz': '6c15889c21ad998d209a09fedb25b6da3cf75f7eef13eaf767434b837a50a7da',
    'HarvardOxford-sub-prob-2mm.nii.gz': '36c1f52a4b5ddaf5c9695a596bf6aa8805f6fc01132e6d308cd116f0f5888c11',
    'HarvardOxford-cortl-prob-1mm.nii.gz': 'c0973f4a32d501a0208d5b87de9ef61d3da6eb3a1d32ffe00b632c8c1505c7f5',
    'HarvardOxford-cortl-prob-2mm.nii.gz': '41efdb587a5c965b6f9014e2ac4362ba0929a58083bea179ebe9e1b549c7e5eb',
}

src, out = Path(sys.argv[1]), Path(sys.argv[2])
if hashlib.sha256(src.read_bytes()).hexdigest() != SHA256.get(src.name):
    raise SystemExit(f'{src}: not the file this script expects')

fsl = nb.as_closest_canonical(nb.load(src))
ref = nb.load(out)
if fsl.shape != ref.shape or not np.allclose(fsl.affine, ref.affine):
    raise SystemExit(f'{src.name}: its RAS grid is not the grid of {out.name}')

x = fsl.get_fdata(dtype=np.float64) / 100
slope = x[x > 0].max() / np.iinfo(np.int16).max
stored = np.round(x / slope).astype(np.int16)

hdr = nb.Nifti1Header()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(stored, fsl.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(fsl.affine, 4)
nii.header.set_qform(fsl.affine, 4)
nii.header.set_xyzt_units(xyz='mm')
nii.header['descrip'] = f'{src.name} / 100, x reversed to RAS'.encode()[:80]
out.unlink()
nii.to_filename(out)
print(out.name, f'slope {slope:.6g}', f'max {stored.max() * slope:.4f}', f'volumes {x.shape[3]}')
