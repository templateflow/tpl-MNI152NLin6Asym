# Diedrichsen2009 in MNI152NLin6Asym

The Diedrichsen2009 atlas labels the lobules of the cerebellum, identified on MRI scans of 20
healthy young participants (labels 1 to 28), and its deep nuclei, identified in 23 other
participants (labels 29 to 34) (Diedrichsen et al., 2009; Diedrichsen et al., 2011). This template
holds the map of the most probable label that the Diedrichsen lab distributes on it; see
`tf::docs/atlases/Diedrichsen2009.md`.

## Files

- `atlas-Diedrichsen2009_res-1_dseg.nii.gz`: the most probable label of each voxel, on the 1 mm
  grid of the template (182 x 218 x 182), with values 0 to 34, every label present, on 164,802
  voxels. It comes from the lab's GitHub repository
  (https://github.com/DiedrichsenLab/cerebellar_atlases/tree/1b62fdc0954d34ed768ec36e81ce6a007dbe9e3c/Diedrichsen_2009,
  commit 1b62fdc): `atl-Anatom_space-MNI_dseg.nii` (sha256
  434471d89ff329e6e14cdecb66998018fe0dcadbbe47781429148d0017598b72), which the lab's README
  describes as "aligned to MNI152NLin6AsymC", "The non-linear asymmetric MNI template used for
  example in FSL (short MNI)". The lab's image covers a box of 153 x 103 x 84 voxels of 1 mm around
  the cerebellum, in LAS voxel order. The JSON sidecar, `atlas-Diedrichsen2009_res-1_dseg.json`,
  records how the copy was made: "Local regridding of the existing MNI-space Diedrichsen anatomical
  atlas onto the full TemplateFlow MNI152NLin6Asym 1 mm grid", with "Interpolation":
  "NearestNeighbor" and "Registration": "Identity in world coordinates; source is already aligned
  to the target template space." Its `SourceVoxelToTargetVoxel` matrix maps voxel (i, j, k) of the
  lab's image to voxel (167 - i, j + 18, k) of this grid; its `Validation` reports that every label
  keeps its voxel count, 164,802 voxels in all. Martin Norgaard proposed the image in
  templateflow/tpl-MNI152NLin6Asym#12, and TemplateFlow committed it, with its table and sidecar,
  on 2026-11-30 (commits a72ae0f and 6cde818; the image and the table are those of the pull
  request, with the same git-annex key and git blob). Applying the sidecar's matrix to the lab's
  image gives this image with 0 differing voxels (checked in December 2026). The sidecar gives the
  lab's file and the reference image (this template's `res-1` T1w, with its sha256) by path;
  TemplateFlow 2.0 replaced the two paths, which pointed to files on the contributor's computer,
  with `Diedrichsen_2009/atl-Anatom_space-MNI_dseg.nii` and
  `bids::tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-1_T1w.nii.gz`. The image is stored as int16
  without scaling since December 2026 (uint8 before; `scripts/set_storage.py`), with the same
  labels.
- `atlas-Diedrichsen2009_dseg.tsv`: the columns `index`, `name` and `color`, one row per label
  (34 rows, from `Left_I_IV` to `Right_Fastigial`). It is the lab's `atl-Anatom.tsv` of the same
  commit, byte for byte (sha256 dc682c847972bd37badaa979526cf22a25bc79cdf50f4f49c107391c517fe7ad).

The lab's folder also holds the probability maps of the 34 labels in this space
(`atl-Anatom_space-MNI_probseg.nii`), both maps on MNI152NLin2009cSymC (`space-MNISym`), a colour
table for FSLeyes (`atl-Anatom.lut`) and the labels projected to the lab's surface representation
of the cerebellum (`atl-Anatom_dseg.label.gii`); TemplateFlow holds none of them in this template.

## License

CC BY 4.0 (`CC-BY-4.0`; text at `tf::docs/licenses/CC-BY-4.0.txt`). The lab's README
(https://github.com/DiedrichsenLab/cerebellar_atlases/blob/6857dfa732de6dd60c94da2f84d0b15ccf316618/README.md)
says: "If not otherwise noted in the contributing paper, the atlases are distributed under a
Creative Commons CC BY (Attribution) license". The README names no version of CC BY; TemplateFlow
reads it as CC BY 4.0. The lab adopted this license with version 1.2 of its collection
(2026-09-12, commit message "Version 1.2 released under more permissive licence (CC BY)"),
which changed no data. Before, at commit 1b62fdc, from which the image was taken, the README said
"CC BY-ND (Attribution - No derivatives)". The lab's `Diedrichsen_2009/atlas_description.json`
says "License": "See LICENSE file"; the repository's only license file, `tpl-SUIT/LICENSE`, puts
"The SUIT template, associated files and atlases" under "a Creative Commons
Attribution-NonCommercial 3.0 Unported License", the license TemplateFlow applies to tpl-SUIT.

## References

- Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). A probabilistic MR atlas of
  the human cerebellum. NeuroImage 46(1):39-46. https://doi.org/10.1016/j.neuroimage.2009.01.045
- Diedrichsen J, Maderwald S, Küper M, Thürling M, Rabe K, Gizewski ER, Ladd ME, Timmann D (2011).
  Imaging the deep cerebellar nuclei: A probabilistic atlas and normalization procedure. NeuroImage
  54(3):1786-1794. https://doi.org/10.1016/j.neuroimage.2010.10.035
