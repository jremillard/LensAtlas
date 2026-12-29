# Relay of two lenses in a confocal microscope

- lens: US6188514B1/tables-2-3
- source: US6188514B1
- example: Tables 2 and 3, figure 6, in text.md
- type: microscope relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Two lens groups that carry the parallel light of a microscope objective on to the scanning part of a
confocal microscope, by Olympus. The first group (Table 2) makes a picture in the middle, the second
one (Table 3) makes the light parallel again. A place between them and the next lens shows a picture
of the pupil of the objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 185 in front of surface 1.
- Entrance pupil diameter 3.42.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is the distance to the next lens
  (Table 4).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.7541 | 7.7321 | 1.48749 / 70.20 |  |
| 2 | -37.5679 | 3.4742 | 1.80610 / 40.95 |  |
| 3 | -102.8477 | 0.6973 | air |  |
| 4 | 84.3099 | 6.0238 | 1.83400 / 37.16 |  |
| 5 | -50.71 | 3.0298 | 1.64450 / 40.82 |  |
| 6 | 40.6619 | 426.734 | air |  |
| 7 | -104.154 | 4.2 | 1.61340 / 43.84 |  |
| 8 | 199.976 | 4 | 1.83400 / 37.17 |  |
| 9 | -202.513 | 0.5 | air |  |
| 10 | 157.532 | 4 | 1.80610 / 40.95 |  |
| 11 | 82.098 | 9.78 | 1.43875 / 94.97 |  |
| 12 | -134.412 | 309.605 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle | angle of the edge ray behind the last surface, for parallel light in front |  | 0 | mrad | 0.1 | printed | text on figure 6: the relay stands in a parallel beam |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced: with the printed distance of 426.734 mm the light leaves parallel, so the tables of both
  groups are right.
- Stop: the objective of Table 1 is 185 mm in front of the first surface.
- Aperture: twice the printed focal length 1.8 mm times the numerical aperture 0.95 of the
  objective.
- The table was read by an AI from the text of the patent and traced before it was taken.
