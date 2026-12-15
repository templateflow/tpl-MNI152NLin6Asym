# Schaefer2018 in MNI152NLin6Asym

The Schaefer2018 parcellations divide the cerebral cortex into 100 to 1000 parcels from the resting
state fMRI of 1489 subjects, each parcel matched to one of the 7 or 17 networks of Yeo et al.
(2011) (Schaefer et al., 2018). The authors distribute them, in the Computational Brain Imaging
Group (CBIG) repository, on the 1 mm and 2 mm grids of this template; see
`tf::docs/atlases/Schaefer2018.md`.

## Files

- `atlas-Schaefer2018_seg-{7n,17n}_scale-{100,200,300,400,500,600,800,1000}_res-{1,2}_dseg.nii.gz`
  (32 images): the parcellations into 100, 200, 300, 400, 500, 600, 800 and 1000 parcels, matched
  to 7 (`seg-7n`) or 17 (`seg-17n`) networks, on the 1 mm (182 x 218 x 182) and 2 mm
  (91 x 109 x 91) grids; int16, with values 0 (outside the cortex) and 1 to the number of parcels.
  They are CBIG's `Schaefer2018_{N}Parcels_{7,17}Networks_order_FSLMNI152_{1,2}mm.nii.gz`, from
  `stable_projects/brain_parcellation/Schaefer2018_LocalGlobal/Parcellations/MNI/`. CBIG's README
  of that folder says they "are aligned with 2mm and 1mm MNI templates coming FSL". TemplateFlow
  took them in May 2019, from CBIG's commit 698c6e3 (2019-05-07,
  https://github.com/ThomasYeoLab/CBIG/tree/698c6e37e1d76954d814211cd09c02b171d89d36/stable_projects/brain_parcellation/Schaefer2018_LocalGlobal/Parcellations/MNI),
  and stored CBIG's float32 values as int16 in RAS voxel order, on the same grids.
  On 2019-09-16 (release v0.14.3) CBIG found that "some of the Schaefer parcels have the
  wrong label names, although the parcel boundaries are correct", and renumbered the
  parcels of some parcellations "so that the parcels within the same network will be grouped
  together". Of the parcellations TemplateFlow holds, this changed the voxel values of the
  17-network images of 500, 600, 800 and 1000 parcels. In December 2026,
  `scripts/update_schaefer2018.py` renumbered those 8 images: CBIG's 1 mm images of 698c6e3 and of
  commit 634f676 (2026-10-01) label the same voxels, and the script maps each old number to
  the one new number of the same voxels, changing nothing else in the files. All 32 images now
  equal CBIG's at 634f676 voxel for voxel (checked in December 2026); the other 24 are the same in
  both CBIG versions.
- `atlas-Schaefer2018_seg-{7n,17n}_scale-{N}_dseg.tsv` (16 tables): the columns `index`, `name` and
  `color` (hexadecimal RGB), one row per parcel. Since December 2026 they are CBIG's
  `freeview_lut/Schaefer2018_{N}Parcels_{7,17}Networks_order.txt` of commit 634f676
  (https://github.com/ThomasYeoLab/CBIG/tree/634f676630929a71297852d01dd92a287103e861/stable_projects/brain_parcellation/Schaefer2018_LocalGlobal/Parcellations/MNI/freeview_lut),
  rewritten by `scripts/update_schaefer2018.py`: index and name as CBIG gives them, and CBIG's red,
  green and blue as `color`. Each table has one row per label of its images (checked in December
  2026). Before, `scripts/schaefer.py` had written them in May 2019 from CBIG's `*_order.txt` of
  698c6e3, with the names CBIG corrected later: every table differed from CBIG's current names, in
  19 of the 100 rows of the 7-network 100-parcel table and in 511 of the 1000 rows of the 17-network
  1000-parcel table. This was raised in templateflow/tpl-MNI152NLin6Asym#4 (May 2020) and
  templateflow/templateflow#172 (May 2024, on the copy in MNI152NLin2009cAsym; a comment of
  2024-08-28 says "Some Schaefer labels are incorrect in templateflow").

CBIG's folder also holds parcellations into 700 and 900 parcels, the `Kong2022_17Networks`
parcellations (100 to 1000 parcels), tables of parcel centroids (`Centroid_coordinates/`) and
colour tables for FSLeyes (`fsleyes_lut/`); TemplateFlow holds none of these.

## License

MIT (`MIT`; text at `docs/licenses/MIT.txt` in this template). CBIG's README
(https://github.com/ThomasYeoLab/CBIG/blob/634f676630929a71297852d01dd92a287103e861/README.md)
says: "See our LICENSE file for license rights and limitations (MIT)." The template's text is
CBIG's `LICENSE.md`
(https://github.com/ThomasYeoLab/CBIG/blob/634f676630929a71297852d01dd92a287103e861/LICENSE.md),
the MIT License with the notice "Copyright (c) 2016 Computational Brain Imaging Group (CBIG)",
which copies must keep. The license covers the whole repository and is written for software; the
Schaefer2018 folders state no license of their own for the parcellations.

## References

- Schaefer A, Kong R, Gordon EM, Laumann TO, Zuo XN, Holmes AJ, Eickhoff SB, Yeo BTT (2018).
  Local-Global parcellation of the human cerebral cortex from intrinsic functional connectivity
  MRI. Cereb Cortex 28(9):3095-3114. https://doi.org/10.1093/cercor/bhx179
- Yeo BTT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, Roffman JL, Smoller JW,
  Zöllei L, Polimeni JR, Fischl B, Liu H, Buckner RL (2011). The organization of the human cerebral
  cortex estimated by intrinsic functional connectivity. J Neurophysiol 106(3):1125-1165.
  https://doi.org/10.1152/jn.00338.2011
