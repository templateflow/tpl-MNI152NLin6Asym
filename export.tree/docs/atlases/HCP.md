# HCP: subcortical structures of the HCP grayordinate spaces

HCP is the subcortical segmentation with which the Human Connectome Project (HCP) Pipelines define
the volume part of their standard grayordinate (CIFTI) spaces: 19 grey matter structures,
labelled with FreeSurfer's values, on the 2 mm grid of this template for the space of 91,282
grayordinates and on a 1.6 mm grid for the space of 170,494 grayordinates. The HCP Pipelines'
README calls these files "the definitions of the subcortical boundaries for the standard
grayordinate spaces" (Coalson et al., 2016). Data in a grayordinate space keep one value per
voxel of these structures and one per vertex of the cortical surface meshes, outside the medial
wall (Glasser et al., 2013). TemplateFlow holds both segmentations, copied from the HCP Pipelines,
with a table of the structures.

## Methods

Glasser et al. (2013) describe the 91,282 grayordinate space as "made up of a standard subcortical
segmentation in 2mm MNI space (from the Conte69 subjects) and the 32k Conte69 mesh of both
hemispheres". The structures are those that FreeSurfer segments: "nucleus accumbens, amygdala,
caudate, cerebellum, ventral diencephalon, hippocampus, pallidum, putamen, and thalamus along with
the midline brain stem", left and right except the brain stem. The segmentation is "the
modal-average subcortical parcellation of these structures across the Conte69 atlas subjects in
2mm MNI space", most likely the label that most subjects have at each voxel (the paper gives no
more detail). The Conte69 subjects are those of Glasser and Van Essen (2011) and Van Essen et al.
(2012). The paper counts "19 subcortical grey matter structures" contributing "about 30k volume
voxels" to the 91,282 grayordinates.

The HCP Pipelines bring each subject's fMRI data onto these structures by parcel-constrained
resampling: "the timecourse in each atlas voxel of a parcel is assigned the value of the Gaussian
weighted average (2mm FWHM to match the surface smoothing) of the nearby voxels in the individual
subject's parcel" (Glasser et al., 2013).

No source read for this page says how the 1.6 mm segmentation was made. It entered the HCP
Pipelines on 2016-04-27 (commit 0c265cf5ea, "templates and atlases for 1.60 Greyordinates
space"); the 2 mm segmentation is in the repository since 2013-03-29 (commit 7a7c66ee4e).

## Files

- `atlas-HCP_res-2_dseg.nii.gz`: the segmentation of the 91,282 grayordinate space, on the 2 mm
  grid of the template (91 x 109 x 91), int16, with the 19 structures on 31,870 voxels. It is the
  HCP Pipelines' `global/templates/91282_Greyordinates/Atlas_ROIs.2.nii.gz` (also in
  `standard_mesh_atlases/`), at tag v4.0.1 (commit 60a0b508abef608928ffb563958b75724ee74057;
  15,795 bytes, sha256 764c5c0139c37f4e0ec288525e8a83f0d5d6821bc82fefcc979c1ac0c35b1cd4), the
  same file at commit ec7295569797 (2026-11-26). HCP stores it as float32 in LAS voxel order.
  TemplateFlow added it on 2019-11-22 (commits 9bdd5fc and 40c0c1c) and stores the same
  labels in the same voxels, as int16 in RAS voxel order. Its 31,870 voxels are exactly the
  volume part of the HCP Pipelines' `91282_Greyordinates.dscalar.nii` (59,412 surface vertices
  and 31,870 voxels), each with the same structure (checked in December 2026 on the file of
  v4.0.1).
- `atlas-HCP_res-6_dseg.nii.gz`: the segmentation of the 170,494 grayordinate space, on a 1.6 mm
  grid (113 x 136 x 113; `res-6` is the template's label of this grid, not a size in millimetres),
  int16, with the same 19 structures on 62,053 voxels. It is
  `global/templates/170494_Greyordinates/Atlas_ROIs.1.60.nii.gz` (also in
  `standard_mesh_atlases/`) of the same tag (25,355 bytes, sha256
  75b295274c31311b4e6c42e7a1804c8a0bc31a12199dcb561f8628afb2ed340b), unchanged at ec7295569797;
  float32 in LAS voxel order upstream. TemplateFlow added it on 2019-11-22 (commit 40c0c1c)
  and stores the same labels in the same voxels, as int16 in RAS voxel order. Its voxels are
  exactly the volume part of `170494_Greyordinates.dscalar.nii` (108,441 surface vertices and
  62,053 voxels), each with the same structure.
- Both images keep the NIfTI extension of HCP's files (code 30, used by Connectome Workbench),
  which carries a label table: the names and colours of the 19 structures, the same as in the
  table below.
- `atlas-HCP_dseg.tsv`: the columns `index` (FreeSurfer's value), `name` and `color`, one row per
  structure, from `CEREBELLUM_LEFT` (8) to `DIENCEPHALON_VENTRAL_RIGHT` (60). New in TemplateFlow
  2.0 (the images had no table before), written from the HCP Pipelines'
  `global/config/FreeSurferSubcorticalLabelTableLut.txt` (sha256
  9a3032695f9257246048353a202eb7b0c7f60c04972e2d5e5b42a0247cce757e, the same file at v4.0.1 and
  v6.0.0; the config's `tables.sources` entry `6Asym-HCP`). Its values are exactly those of the
  images. As in HCP's table, `PALLIDUM_LEFT` is #0c30ff and `PALLIDUM_RIGHT` #0d30ff, where every
  other left and right pair shares one colour.

The HCP Pipelines' `global/templates/` also hold the grayordinate templates
(`91282_Greyordinates.dscalar.nii`, `170494_Greyordinates.dscalar.nii`); TemplateFlow holds neither.
The surface part of the 91,282 and 170,494 grayordinate spaces, the 32k and 59k fs_LR meshes with
their medial-wall masks, is in TemplateFlow's tpl-fsLR (`tf:fsLR:README.md`).

## License

`LicenseRef-HCPpipelines` (text at `docs/licenses/LicenseRef-HCPpipelines.txt` in this template).
The HCP Pipelines' license
(https://github.com/Washington-University/HCPpipelines/blob/ec7295569797d08deae36df1821bb07e40c65cea/LICENSE.md)
says: "Redistribution and use in source and binary forms, with or without modification, is
permitted provided that the following conditions are met:", followed by three conditions: keep
the copyright notice, reproduce it with binary redistributions, and do not use the names of the
universities, the HCP or the contributors to promote derived products. The license is written for
"Human Connectome Project Pipelines = THIS SOFTWARE" and covers the repository "except for
files/folders mentioned below in "Other licenses""; it says nothing about data, and its list of
other licenses does not name `global/templates/`. TemplateFlow applies it to the segmentations
because they come from that repository.

## References

- Coalson T, Glasser M, Harms M, Van Essen D (2016). `standard_mesh_atlases/00_README.txt`, HCP
  Pipelines.
  https://github.com/Washington-University/HCPpipelines/blob/ec7295569797d08deae36df1821bb07e40c65cea/global/templates/standard_mesh_atlases/00_README.txt
- Glasser MF, Sotiropoulos SN, Wilson JA, Coalson TS, Fischl B, Andersson JL, Xu J, Jbabdi S,
  Webster M, Polimeni JR, Van Essen DC, Jenkinson M (2013). The minimal preprocessing pipelines for
  the Human Connectome Project. NeuroImage 80:105-124.
  https://doi.org/10.1016/j.neuroimage.2013.04.127
- Glasser MF, Van Essen DC (2011). Mapping human cortical areas in vivo based on myelin content as
  revealed by T1- and T2-weighted MRI. J Neurosci 31(32):11597-11616.
  https://doi.org/10.1523/JNEUROSCI.2180-11.2011
- Van Essen DC, Glasser MF, Dierker DL, Harwell J, Coalson T (2012). Parcellations and hemispheric
  asymmetries of human cerebral cortex analyzed on surface-based atlases. Cereb Cortex
  22(10):2241-2262. https://doi.org/10.1093/cercor/bhr291
