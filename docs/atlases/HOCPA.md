# HOCPA in MNI152NLin6Asym

The Harvard-Oxford cortical structural atlas (HOCPA) gives, for every voxel, the probability that it
belongs to each of 48 cortical areas, each covering both hemispheres, from segmentations by the
Harvard Center for Morphometric Analysis (FSL cites Makris et al., 2006; Frazier et al., 2005;
Desikan et al., 2006; Goldstein et al., 2007). FSL distributes it, with its maximum-probability
images, on the 1 mm and 2 mm grids of this template; see `tf::docs/atlases/HOCPA.md`.

## Files

- `atlas-HOCPA_res-{1,2}_probseg.nii.gz`: the 48 probability maps, one volume per area in the
  order of the tables below (the volume counted from 1 is the row's `index`), on the 1 mm
  (182 x 218 x 182) and 2 mm (91 x 109 x 91) grids. Since December 2026 they are FSL's
  `HarvardOxford-cort-prob-1mm.nii.gz` and `HarvardOxford-cort-prob-2mm.nii.gz`, from the
  `HarvardOxford/` folder of FSL's data_atlases repository at tag 2103.0
  (https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/tree/2103.0/HarvardOxford; sha256
  436f8102caeae2488946be092387faf0672b15ed7e09691ff0c9fff4901bcd4c and
  af50597837d6eb6d8116f51505f62368ef81835806ba90b1669f328780ad689f), rewritten by
  `scripts/harvard_oxford_probseg.py`. FSL stores them in LAS voxel order on the same grids, so the
  script only reverses the x axis to the template's RAS order, with no interpolation; it divides
  FSL's percentages by 100 and stores the result as int16 with `scl_slope` = max / 32767 and
  `scl_inter` 0, where max is the largest probability of the image (1.0 at 1 mm, 0.98 at 2 mm).
  The images read as FSL's probabilities within 1.6e-5, with the same non-zero voxels.
  From May 2019 to December 2026 both images held only zeros, like those of HOCPAL (reported for
  the lateralized 1 mm image in templateflow/templateflow#90). Running the version of
  `scripts/sanitize.py` of 2019-05-09 (commit 8986f28) twice over FSL's files, the second time over
  its own scaled output, gives exactly those zeros, which is most likely what happened.
- `atlas-HOCPA_seg-{th0,th25,th50}_res-{1,2}_dseg.nii.gz`: FSL's maximum-probability images,
  `HarvardOxford-cort-maxprob-thr{0,25,50}-{1,2}mm.nii.gz`. Each labelled voxel holds the area of
  highest probability in FSL's 4D image of the same resolution, where that probability is above 0
  (th0), at least 25% (th25) or at least 50% (th50); the six images follow this rule in every voxel
  (checked in December 2026). TemplateFlow took them in May 2019 from the Harvard-Oxford archive on
  NITRC (`HarvardOxford.tgz`, https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz, sha256
  43f3cf29ea8b019d15247428c9a26569045f0637d5c40d144da821a6c324cfcf) and reoriented them to RAS.
  Their voxels equal those of FSL's files, in that package and in data_atlases 2103.0 alike. Every
  label is present except label 10 in the 1 mm th50 image, which FSL's image lacks too. They are
  stored as int16 without scaling since December 2026 (uint8 before; `scripts/set_storage.py`), with
  the same labels.
- `atlas-HOCPA_dseg.tsv` and `atlas-HOCPA_probseg.tsv`: the same 48 rows, with the columns
  `index`, `name` and `xyz`, written from FSL's `HarvardOxford-Cortical.xml` (data_atlases
  2103.0, sha256 b8eb5ba5e787a4d3b442f75041f533f31b278a83e467bd2ab22438c1cff36581; the config's
  `tables.sources` entries `6Asym-HOCPA` and `6Asym-HOCPA-probseg`). `index` is FSL's index plus 1.
  FSL's documentation explains why: "the index values in these xml files are equal to the volume
  number of the corresponding structure in the 4D prob atlases, but are one less than the number
  of the corresponding label in the maxprob atlases" (FSL counts volumes from 0). `xyz` is FSL's
  reference point of the area, the attributes x, y and z of the XML, which FSL's format calls "a
  pre- calculated "centre-of-gravity" for this region", given as voxel coordinates of FSL's 2 mm
  image. FSL gives them in its LAS voxel order; the tables give the voxel indices (i, j, k) of this
  template's res-2 grid, with i = 90 - x, as the JSON sidecars of both tables say. Every point lies
  inside its area in the 2 mm th0 image (48 of 48), but not at its centre of mass: the areas span
  both hemispheres, and the points lie a median 18.7 voxels from the centre of mass of their area
  in that image. The dseg table had FSL's index, counted from 0, and 26 of the 48 areas until
  January 2026; the probseg table is new in TemplateFlow 2.0.

TemplateFlow holds every image of this atlas that FSL distributes. FSL's documentation of the
atlas is at https://fsl.fmrib.ox.ac.uk/fsl/docs/other/datasets.html.

## License

CC BY-SA 4.0 (`CC-BY-SA-4.0`; text at `tf::docs/licenses/CC-BY-SA-4.0.txt`). FSL's license page
(https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) says: "The Cerebellum and Harvard-Oxford atlases,
whilst not being the property of Oxford, are released under the CC BY-SA 4.0 licence". FSL has said
so since 2025-08-05; before, the page put these atlases under "the terms of the main FSL licence
above", adding that they "should therefore not be used for commercial purposes".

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
