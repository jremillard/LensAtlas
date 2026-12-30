# Lens with exchangeable front groups for a still video camera, short focal length

- lens: US5329400A/table-I-short
- source: US5329400A
- example: Table I, short focal length in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Focal length changeable lens". It has
7 elements with spherical surfaces only. The focal length is 7.31 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.54 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.938 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | -3.276 | 0.1 | air |  |
| 3 | 7.123 | 1.25 | 1.7725 / 49.6 | element 2 |
| 4 | -10.785 | 0.45 | air |  |
| 5 | -4.359 | 1.5 | 1.84666 / 23.8 | element 3 |
| 6 | 234.195 | 1.05 | air |  |
| 7 | -4.141 | 1.25 | 1.7725 / 49.6 | element 4 |
| 8 | -3.926 | 3.56 | air |  |
| 9 | 15.55 | 1.6 | 1.62041 / 60.3 | element 5 |
| 10 | infinity | 0.1 | air |  |
| 11 | 15.55 | 1.6 | 1.62041 / 60.3 | element 6 |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 5 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | -0.02546298 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.31 | mm | 0.0292 | printed | Table I, short focal length in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens changes its focal length by exchanging its front: group I and III give the long focal
  length, group II and III the short one. Surface 1 here is R_19 of the table.
- The stop follows from the printed distance D = 11.70 mm between the stop and the third group.
- The table was read by an AI from the text of the patent and traced before it was taken.
