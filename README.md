# FSL's MNI ICBM 152 nonlinear 6th generation asymmetric template

The T1-weighted standard-space template of FSL, "the asymmetric counterpart to the "MNI ICBM 152
non-linear 6th Generation Symmetric Average Brain" atlas", as FSL's documentation of its standard
templates (https://fsl.fmrib.ox.ac.uk/fsl/docs/other/datasets.html) calls it, adding "Kindly
supplied by Andrew Janke". It is the volumetric standard space of FSL and of the Human Connectome
Project (HCP) Pipelines (Glasser et al., 2013). FSL distributes it at 0.5, 1 and 2 mm, with brain
masks at 1 and 2 mm; the HCP Pipelines add 0.7 mm and 0.8 mm versions and a T2-weighted template.
TemplateFlow holds FSL's and the HCP Pipelines' files, seven atlases and the transforms from the
MNIInfant templates.

## Participants

FSL's documentation says only that the template "is derived from 152 structural images, averaged
together after high-dimensional nonlinear registration into the common MNI152 co-ordinate system".
No source found gives the subjects, scanners or sequences of these images, or says whether they
are the 152 subjects of the MNI's linear ICBM152 template, whose name the coordinate system
carries.

## Methods

Andrew Janke described how he made it, in templateflow/templateflow#6 (2019-01-17): "Yes, I made the
FSL model. It was made using a nigh on identical method to Vlad's. We were in the same room at the
time under Louis and were pretty much writing code to do this at the same time. Perhaps mine
predated his slightly. My Perl version was volgenmodel (https://github.com/andrewjanke/volgenmodel)
vlads was in Ruby IIRC." In the same thread, Vladimir Fonov wrote that "in 2006 we did not create
asymmetric version" of the MNI's own 6th generation model, and Andrew Janke gave Evans et al. (2012)
as the likely reference to cite. No source found gives the parameters of this template's
registrations or the number of its iterations.

The HCP Pipelines distribute 0.7 mm and 0.8 mm T1w and T2w versions of the template and register
their data to the 0.7 mm images (`T1wTemplate` and `T2wTemplate` in
`Examples/Scripts/PreFreeSurferPipelineBatch.sh`). No source found says how they were resampled or
where the T2w template comes from.

## Files

`res-1`, `res-2` and `res-3` and their masks are FSL's files of `data/standard` (FSL 6.0.4); the
`res-4` and `res-5` files are those of the HCP Pipelines' `global/templates/` (v4.0.1). Each holds
the same voxels as its source: `scripts/sanitize.py` reoriented the images to RAS, stored them as
int16 (uint8 for masks) and set their sform and qform codes to 4 (MNI152). The HCP Pipelines also
distribute 1 mm and 2 mm T1w images, which differ from FSL's in their lowest slice (z = -72 mm,
where HCP's copies hold zeros that FSL's do not), and 1 mm and 2 mm T2w images; TemplateFlow holds
FSL's T1w images and none of the HCP's at these resolutions. The `res` index is not a size in
millimetres: `res-3` is 0.5 mm, `res-4` 0.7 mm, `res-5` 0.8 mm and `res-6` 1.6 mm.

| Files | Content |
|---|---|
| `res-1` `T1w`, `desc-brain_T1w`, `desc-brain_mask` | The template at 1 mm (182 x 218 x 182 voxels; values 0 to 9999): FSL's `MNI152_T1_1mm`, `_brain` and `_brain_mask` |
| `res-1` `desc-HippocampusDil8_mask` | FSL's `MNI152_T1_1mm_Hipp_mask_dil8` (139,123 voxels) |
| `res-2` `T1w`, `desc-brain_T1w`, `desc-brain_mask` | The template at 2 mm (91 x 109 x 91 voxels; values 0 to 9968): FSL's `MNI152_T1_2mm`, `_brain` and `_brain_mask` |
| `res-2` `desc-LR_T1w`, `desc-b0_mask`, `desc-eyes_mask` | FSL's `MNI152_T1_2mm_LR-masked` (values 0 to 255), `MNI152_T1_2mm_b0` and `MNI152_T1_2mm_eye_mask` |
| `res-2` `desc-dilBrain_mask` | FSL's `MNI152_T1_2mm_brain_mask_dil` (292,019 voxels), the HCP Pipelines' 2 mm brain mask (`Template2mmMask`) |
| `res-3` `T1w` | The template at 0.5 mm (364 x 436 x 364 voxels; values 0 to 250): FSL's `MNI152_T1_0.5mm` |
| `res-4` `T1w`, `T2w`, `desc-brain_T1w`, `desc-brain_T2w`, `desc-brain_mask` | The HCP Pipelines' 0.7 mm images (260 x 311 x 260 voxels; T1w 0 to 255, T2w -2 to 356) |
| `res-5` (the same five files) | The HCP Pipelines' 0.8 mm images (227 x 272 x 227 voxels) |
| `from-MNIInfant+{1..11}_mode-image_xfm.h5` | Transforms from each cohort of MNIInfant to this template (below) |
| `atlas-*` | Seven atlases (below) |

The dilated brain mask was added on 2019-11-22 with the HCP Pipelines' files, as
`res-02_atlas-HCP_desc-dilBrain_mask`; it is not made from the HCP segmentation, 42 of whose
brain-stem voxels lie outside it, and TemplateFlow 2.0 names it without `atlas-HCP`.

The eleven `from-MNIInfant+N` files are ANTs composite transforms (an affine and a displacement
field on the `res-1` grid) that map the MNIInfant template of each cohort onto this one. Mathias
Goncalves added them on 2025-08-08, with `scripts/mniinfant-to-mni152nlin6asym.py`; as committed,
that script uses a mask of MNIInfant's cohort 1 for both templates, so it does not reproduce the
files as written.

TemplateFlow 2.0 removes twelve files (their old names keep serving their last content):
`from-MNI152NLin2009cAsym_mode-image_xfm.h5`, which maps images of this template onto
MNI152NLin2009cAsym, the direction opposite to its name (templateflow/tpl-MNI152NLin6Asym#9), and
its affine part `from-MNI152NLin2009cAsym_mode-image_xfm.mat`, which aligns the templates in neither
direction; and the five DiFuMo images and their five tables, which TemplateFlow had resampled from
MNI152NLin2009cAsym, most likely with that transform (DiFuMo stays in MNI152NLin2009cAsym). To move
images of this template onto MNI152NLin2009cAsym, use
`tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5` in tpl-MNI152NLin2009cAsym; no file
of TemplateFlow maps MNI152NLin2009cAsym onto this template.

In December 2026, TemplateFlow wrote the Harvard-Oxford probability images again from FSL's (the
earlier copies held zeros, or FSL's values times 0.0001), stored the 21 label images that were uint8
as int16, updated Schaefer2018 to CBIG's current files and corrected the Buckner2011 tables;
`CHANGES` and the pages of these atlases give the details.

## Atlases

Each atlas has a page in `docs/atlases/`. The atlases that other templates hold too have a shared
description in the TemplateFlow Archive, which their page points to:
`tf::docs/atlases/Buckner2011.md`, `tf::docs/atlases/Diedrichsen2009.md`,
`tf::docs/atlases/HOCPA.md`, `tf::docs/atlases/HOCPAL.md`, `tf::docs/atlases/HOSPA.md` and
`tf::docs/atlases/Schaefer2018.md`.

| Atlas | Content | Files | Page |
|---|---|---|---|
| Buckner2011 | Cerebellar parcellations into the 7 and 17 networks of Yeo et al. (2011) (Buckner et al., 2011) | `seg-{7n,17n}`, `res-1` | [docs/atlases/Buckner2011.md](docs/atlases/Buckner2011.md) |
| Diedrichsen2009 | Cerebellar lobules and deep nuclei, 34 labels (Diedrichsen et al., 2009, 2011) | `res-1` | [docs/atlases/Diedrichsen2009.md](docs/atlases/Diedrichsen2009.md) |
| HCP | The 19 subcortical structures of the HCP grayordinate spaces (Glasser et al., 2013) | `res-2`, `res-6` | [docs/atlases/HCP.md](docs/atlases/HCP.md) |
| HOCPA | Harvard-Oxford cortical atlas, 48 areas (Makris et al., 2006) | `seg-{th0,th25,th50}` and probabilities, `res-{1,2}` | [docs/atlases/HOCPA.md](docs/atlases/HOCPA.md) |
| HOCPAL | Harvard-Oxford cortical atlas, left and right labelled apart, 96 areas | as HOCPA | [docs/atlases/HOCPAL.md](docs/atlases/HOCPAL.md) |
| HOSPA | Harvard-Oxford subcortical atlas, 21 structures | as HOCPA | [docs/atlases/HOSPA.md](docs/atlases/HOSPA.md) |
| Schaefer2018 | Cortical parcellations of 100 to 1000 parcels, matched with 7 and 17 networks (Schaefer et al., 2018) | `seg-{7n,17n}`, eight scales, `res-{1,2}` | [docs/atlases/Schaefer2018.md](docs/atlases/Schaefer2018.md) |

## License

FSL distributes the template with no license of its own and points to FSL's licence, whose terms are
for non-commercial use. TemplateFlow applies that licence (`LicenseRef-FMRIB-FSL`, in `LICENSE`) to
every file outside the atlases, the HCP Pipelines' 0.7 mm and 0.8 mm images included: they are
versions of the template, while the HCP atlas is the HCP's own work. The atlases have their own
licenses: Harvard-Oxford CC BY-SA 4.0 (`tf::docs/licenses/CC-BY-SA-4.0.txt`), Buckner2011 and
Diedrichsen2009 CC BY 4.0 (`tf::docs/licenses/CC-BY-4.0.txt`; the lab names no version, and
TemplateFlow reads it as 4.0), Schaefer2018 MIT (`docs/licenses/MIT.txt`) and HCP the HCP Pipelines'
license (`docs/licenses/LicenseRef-HCPpipelines.txt`). Their pages quote each source.

## References

- Buckner RL, Krienen FM, Castellanos A, Diaz JC, Yeo BTT (2011). The organization of the human
  cerebellum estimated by intrinsic functional connectivity. J Neurophysiol 106(5):2322-2345.
  https://doi.org/10.1152/jn.00339.2011
- Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). A probabilistic MR atlas of
  the human cerebellum. NeuroImage 46(1):39-46. https://doi.org/10.1016/j.neuroimage.2009.01.045
- Diedrichsen J, Maderwald S, Küper M, Thürling M, Rabe K, Gizewski ER, Ladd ME, Timmann D
  (2011). Imaging the deep cerebellar nuclei: A probabilistic atlas and normalization procedure.
  NeuroImage 54(3):1786-1794. https://doi.org/10.1016/j.neuroimage.2010.10.035
- Evans AC, Janke AL, Collins DL, Baillet S (2012). Brain templates and atlases. NeuroImage
  62(2):911-922. https://doi.org/10.1016/j.neuroimage.2012.01.024
- Glasser MF, Sotiropoulos SN, Wilson JA, Coalson TS, Fischl B, Andersson JL, Xu J, Jbabdi S,
  Webster M, Polimeni JR, Van Essen DC, Jenkinson M (2013). The minimal preprocessing pipelines for
  the Human Connectome Project. NeuroImage 80:105-124.
  https://doi.org/10.1016/j.neuroimage.2013.04.127
- Makris N, Goldstein JM, Kennedy D, Hodge SM, Caviness VS, Faraone SV, Tsuang MT, Seidman LJ
  (2006). Decreased volume of left and total anterior insular lobule in schizophrenia. Schizophr
  Res 83(2-3):155-171. https://doi.org/10.1016/j.schres.2005.11.020
- Schaefer A, Kong R, Gordon EM, Laumann TO, Zuo XN, Holmes AJ, Eickhoff SB, Yeo BTT (2018).
  Local-Global Parcellation of the Human Cerebral Cortex from Intrinsic Functional Connectivity MRI.
  Cereb Cortex 28(9):3095-3114. https://doi.org/10.1093/cercor/bhx179
- Yeo BTT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, Roffman JL, Smoller JW,
  Zöllei L, Polimeni JR, Fischl B, Liu H, Buckner RL (2011). The organization of the human cerebral
  cortex estimated by intrinsic functional connectivity. J Neurophysiol 106(3):1125-1165.
  https://doi.org/10.1152/jn.00338.2011
