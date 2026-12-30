# Lens with exchangeable front groups for a still video camera, long focal length

- lens: US5329400A/table-I-long
- source: US5329400A
- example: Table I, long focal length in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Focal length changeable lens". It has
7 elements with spherical surfaces only. The focal length is 14 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.93 behind surface 8, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8 | 2 | 1.7995 / 42.3 | element 1 |
| 2 | 117.519 | 1.04 | air |  |
| 3 | 19.914 | 0.9 | 1.68893 / 31.1 | element 2 |
| 4 | 5.341 | 0.8 | air |  |
| 5 | -5.501 | 0.9 | 1.68893 / 31.1 | element 3 |
| 6 | 4.17 | 1.2 | air |  |
| 7 | 10.707 | 2.23 | 1.713 / 53.9 | element 4 |
| 8 | -5.166 | 12.63 | air |  |
| 9 | 15.55 | 1.6 | 1.62041 / 60.3 | element 5 |
| 10 | infinity | 0.1 | air |  |
| 11 | 15.55 | 1.6 | 1.62041 / 60.3 | element 6 |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 5 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | -0.0683406 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | Table I, long focal length in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens changes its focal length by exchanging its front: group I and III give the long focal
  length, group II and III the short one. Group II (surfaces 9 to 16 of the table) is taken out
  here.
- The space behind surface 8 is the sum of the printed spaces and thicknesses. The stop follows from
  the printed distance D = 11.70 mm between the stop and the third group.
- The table was read by an AI from the text of the patent and traced before it was taken.
