# Buckner2011 in MNI152NLin6Asym

The Buckner2011 parcellations assign each voxel of the cerebellum to one of the 7 or 17 cerebral
networks of Yeo et al. (2011), from the resting state fMRI of 1000 subjects (Buckner et al., 2011).
This template holds the versions that the Diedrichsen lab distributes on it; see
`tf::docs/atlases/Buckner2011.md`.

## Files

- `atlas-Buckner2011_seg-{7n,17n}_res-1_dseg.nii.gz`: the 7-network and 17-network parcellations
  on the 1 mm grid of the template (182 x 218 x 182), with values 0 to 7 and 0 to 17, every network
  present, on 185,545 and 180,674 voxels. They come from the lab's GitHub repository
  (https://github.com/DiedrichsenLab/cerebellar_atlases/tree/1b62fdc0954d34ed768ec36e81ce6a007dbe9e3c/Buckner_2011,
  commit 1b62fdc): `atl-Buckner7_space-MNI_dseg.nii` (sha256
  30103f765a72ef4ffcc58b0d7df4762e674ac8715900fe1578e59a18dced9416) and
  `atl-Buckner17_space-MNI_dseg.nii` (sha256
  31d0bae8bee73c119ed940f3959fb08e603ed8ebfbf44a51f42b322be77a13ae). The lab's README describes
  `space-MNI` files as "aligned to MNI152NLin6AsymC", "The non-linear asymmetric MNI template used
  for example in FSL (short MNI)"; its images cover a box of 141 x 95 x 87 voxels of 1 mm around the
  cerebellum. TemplateFlow added them on 2026-10-07 (commit 5123ec0) with no script or sidecar
  saying how they were made. They are the lab's images placed on this grid at the same world
  coordinates: the lab's voxels map to this grid by whole-voxel offsets, with no interpolation, and
  0 voxels differ, every network keeping its voxel count (checked in December 2026). The 3 lowest
  slices of the lab's box lie below this grid and hold no labels. The images are stored as int16
  without scaling since December 2026 (uint8 before; `scripts/set_storage.py`), with the same
  labels.
- `atlas-Buckner2011_seg-{7n,17n}_dseg.tsv`: the columns `index`, `name` and `color`, one row per
  network. TemplateFlow copied them from the lab's `atl-Buckner7.tsv` and `atl-Buckner17.tsv` of
  the same commit (sha256 51afccd0fbda343ec78e0d5d89b5b9adcbdb09f48ed352b97bf769d083d9194a and
  7a517d0fa0c947673087ddf3d04af7a85ef01d5e8336923448e95db19a0538d2; commit 69f3e0e, 2026-10-07).
  In December 2026 it corrected the lab's slips, as it had in tpl-SUIT on 2026-12-09: network
  6 of the 7-network table, "Netowrk6", became "Network6"; networks 8 and 9 of the 17-network
  table, "Networks_8" and "Networks_9", became "Network_8" and "Network_9"; and the colours of
  networks 1 and 7 of the 7-network table, #771286 and #cc3e4e, became #781286 and #cd3e4e, as the
  lab's colour tables (`.lut`) and GIFTI files have them.

The lab's folder also holds confidence maps named for this space
(`atl-Buckner7_desc_confid_space-MNI.nii`, `atl-Buckner17_desc-confid_space-MNI.nii`; the first is
byte for byte the lab's SUIT file `atl-Buckner7_desc-confid_space-SUIT.nii`), colour tables for
FSLeyes (`atl-Buckner7.lut`, `atl-Buckner17.lut`) and the parcellations projected to the lab's
surface representation of the cerebellum (`atl-Buckner{7,17}_dseg.label.gii`); TemplateFlow holds
none of them in this template. The authors distribute their own maps through FreeSurfer
(https://surfer.nmr.mgh.harvard.edu/fswiki/CerebellumParcellation_Buckner2011), on "the FSL MNI152
1mm template interpolated and intensity normalized into a 256 x 256 x 256 1mm-isotropic volume",
with a loose and a tight cerebellar mask; TemplateFlow holds none of those files.

## License

CC BY 4.0 (`CC-BY-4.0`; text at `tf::docs/licenses/CC-BY-4.0.txt`). The lab's README
(https://github.com/DiedrichsenLab/cerebellar_atlases/blob/6857dfa732de6dd60c94da2f84d0b15ccf316618/README.md)
says: "If not otherwise noted in the contributing paper, the atlases are distributed under a
Creative Commons CC BY (Attribution) license". The README names no version of CC BY; TemplateFlow
reads it as CC BY 4.0. The lab adopted this license with version 1.2 of its collection
(2026-09-12, commit message "Version 1.2 released under more permissive licence (CC BY)"),
which changed no data. Before, at commit 1b62fdc, from which TemplateFlow took the files, the
README said "CC BY-ND (Attribution - No derivatives)". The lab's
`Buckner_2011/atlas_description.json` says "License": "See LICENSE file"; the repository's only
license file, `tpl-SUIT/LICENSE`, puts "The SUIT template, associated files and atlases" under
"a Creative Commons Attribution-NonCommercial 3.0 Unported License", the license TemplateFlow
applies to tpl-SUIT.

## References

- Buckner RL, Krienen FM, Castellanos A, Diaz JC, Yeo BTT (2011). The organization of the human
  cerebellum estimated by intrinsic functional connectivity. J Neurophysiol 106(5):2322-2345.
  https://doi.org/10.1152/jn.00339.2011
- Yeo BTT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, Roffman JL, Smoller JW,
  Zöllei L, Polimeni JR, Fischl B, Liu H, Buckner RL (2011). The organization of the human cerebral
  cortex estimated by intrinsic functional connectivity. J Neurophysiol 106(3):1125-1165.
  https://doi.org/10.1152/jn.00338.2011
