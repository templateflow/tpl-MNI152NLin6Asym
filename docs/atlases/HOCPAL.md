# HOCPAL in MNI152NLin6Asym

The lateralized Harvard-Oxford cortical structural atlas (HOCPAL) splits each of the 48 cortical
areas of HOCPA into a left and a right label (96 labels, odd on the left, even on the right), from
segmentations by the Harvard Center for Morphometric Analysis (FSL cites Makris et al., 2006;
Frazier et al., 2005; Desikan et al., 2006; Goldstein et al., 2007). The Harvard-Oxford archive on
NITRC holds it, with its maximum-probability images, on the 1 mm and 2 mm grids of this template;
see `tf::docs/atlases/HOCPAL.md`.

## Files

All the files come from the Harvard-Oxford archive on NITRC, `HarvardOxford.tgz`
(https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz, sha256
43f3cf29ea8b019d15247428c9a26569045f0637d5c40d144da821a6c324cfcf), the file nilearn also fetches.
FSL's data_atlases repository, from which this template takes HOCPA and HOSPA, has no lateralized
atlas.

- `atlas-HOCPAL_res-{1,2}_probseg.nii.gz`: the 96 probability maps, one volume per label in the
  order of the tables below (the volume counted from 1 is the row's `index`), on the 1 mm
  (182 x 218 x 182) and 2 mm (91 x 109 x 91) grids. Since December 2026 they are the package's
  `data/atlases/HarvardOxford/HarvardOxford-cortl-prob-1mm.nii.gz` and
  `HarvardOxford-cortl-prob-2mm.nii.gz` (sha256
  c0973f4a32d501a0208d5b87de9ef61d3da6eb3a1d32ffe00b632c8c1505c7f5 and
  41efdb587a5c965b6f9014e2ac4362ba0929a58083bea179ebe9e1b549c7e5eb), rewritten by
  `scripts/harvard_oxford_probseg.py`. FSL stores them in LAS voxel order on the same grids, so the
  script only reverses the x axis to the template's RAS order, with no interpolation; it divides
  FSL's percentages by 100 and stores the result as int16 with `scl_slope` = max / 32767 and
  `scl_inter` 0, where max is the largest probability of the image (1.0 at 1 mm, 0.96 at 2 mm).
  The images read as FSL's probabilities within 1.6e-5, with the same non-zero voxels.
  From May 2019 to December 2026 both images held only zeros, as templateflow/templateflow#90
  reported for the 1 mm image. Running the version of `scripts/sanitize.py` of 2019-05-09
  (commit 8986f28) twice over FSL's files, the second time over its own scaled output, gives
  exactly those zeros, which is most likely what happened.
- `atlas-HOCPAL_seg-{th0,th25,th50}_res-{1,2}_dseg.nii.gz`: the package's maximum-probability
  images, `HarvardOxford-cortl-maxprob-thr{0,25,50}-{1,2}mm.nii.gz`. Each labelled voxel holds the
  label of highest probability in FSL's 4D image of the same resolution, where that probability is
  above 0 (th0), at least 25% (th25) or at least 50% (th50); the six images follow this rule in
  every voxel (checked in December 2026). TemplateFlow took them in May 2019 and reoriented them to
  RAS; their voxels equal those of FSL's files. Every label is present except, at th50, labels 19,
  20 and 93 in the 1 mm image and labels 93 and 94 in the 2 mm image, which FSL's images lack too.
  They are stored as int16 without scaling since December 2026 (uint8 before;
  `scripts/set_storage.py`), with the same labels.
- `atlas-HOCPAL_dseg.tsv` and `atlas-HOCPAL_probseg.tsv`: the same 96 rows, with the columns
  `index`, `name` and `xyz`, written from the package's
  `data/atlases/HarvardOxford-Cortical-Lateralized.xml` (sha256
  c4dcb7830b9006dc2f1f62ddb29f890122b0638a7418e0f6fb736f85f678f61b; the config's
  `tables.sources` entries `6Asym-HOCPAL` and `6Asym-HOCPAL-probseg`). `index` is FSL's index plus
  1. FSL's documentation explains why: "the index values in these xml files are equal to the volume
  number of the corresponding structure in the 4D prob atlases, but are one less than the number
  of the corresponding label in the maxprob atlases" (FSL counts volumes from 0). `xyz` is FSL's
  reference point of the label, the attributes x, y and z of the XML, which FSL's format calls "a
  pre- calculated "centre-of-gravity" for this region", given as voxel coordinates of FSL's 2 mm
  image. FSL gives them in its LAS voxel order; the tables give the voxel indices (i, j, k) of this
  template's res-2 grid, with i = 90 - x, as the JSON sidecars of both tables say. Every point lies
  inside its label in the 2 mm th0 image (96 of 96), but not at its centre of mass: the points lie
  a median 3.8 voxels, and up to 23.3 voxels, from the centre of mass of their label in that image.
  The probseg table is new in TemplateFlow 2.0.

The dseg table has changed twice. TemplateFlow's table of May 2019 had FSL's index, counted from 0,
and 52 of the 96 labels, so that each row gave the name of the label of the next value (the row of
index 1 said "Right Frontal Pole", where the images hold the left frontal pole).
templateflow/tpl-MNI152NLin6Asym#11, merged on 2026-12-11, replaced it with the table of nilearn's
`fetch_atlas_harvard_oxford()`: a row 0, "Background", and rows 1 to 96. TemplateFlow 2.0 writes
FSL's table instead (decided in December 2026): the names of FSL's XML, without a Background row,
and FSL's reference points. The names are those of nilearn's table except in rows 81, 82, 85 and 86,
where FSL writes "Frontal Operculum Cortex" and "Parietal Operculum Cortex" and nilearn's table
"Frontal Opercular Cortex" and "Parietal Opercular Cortex".

TemplateFlow holds every image of this atlas in the archive.

## License

CC BY-SA 4.0 (`CC-BY-SA-4.0`; text at `tf::docs/licenses/CC-BY-SA-4.0.txt`). FSL's license page
(https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) says: "The Cerebellum and Harvard-Oxford atlases,
whilst not being the property of Oxford, are released under the CC BY-SA 4.0 licence". FSL has said
so since 2025-08-05; before, the page put these atlases under "the terms of the main FSL licence
above", adding that they "should therefore not be used for commercial purposes". The NITRC archive,
from which the lateralized images come, states no license of its own.

## References

- Desikan RS, Ségonne F, Fischl B, Quinn BT, Dickerson BC, Blacker D, Buckner RL, Dale AM, Maguire
  RP, Hyman BT, Albert MS, Killiany RJ (2006). An automated labeling system for subdividing the
  human cerebral cortex on MRI scans into gyral based regions of interest. NeuroImage
  31(3):968-980. https://doi.org/10.1016/j.neuroimage.2006.01.021
- Frazier JA, Chiu S, Breeze JL, Makris N, Lange N, Kennedy DN, Herbert MR, Bent EK, Koneru VK,
  Dieterich ME, Hodge SM, Rauch SL, Grant PE, Cohen BM, Seidman LJ, Caviness VS, Biederman J
  (2005). Structural brain magnetic resonance imaging of limbic and thalamic volumes in pediatric
  bipolar disorder. Am J Psychiatry 162(7):1256-1265. https://doi.org/10.1176/appi.ajp.162.7.1256
- Goldstein JM, Seidman LJ, Makris N, Ahern T, O'Brien LM, Caviness VS, Kennedy DN, Faraone SV,
  Tsuang MT (2007). Hypothalamic abnormalities in schizophrenia: sex effects and genetic
  vulnerability. Biol Psychiatry 61(8):935-945. https://doi.org/10.1016/j.biopsych.2006.06.027
- Makris N, Goldstein JM, Kennedy D, Hodge SM, Caviness VS, Faraone SV, Tsuang MT, Seidman LJ
  (2006). Decreased volume of left and total anterior insular lobule in schizophrenia. Schizophr
  Res 83(2-3):155-171. https://doi.org/10.1016/j.schres.2005.11.020
