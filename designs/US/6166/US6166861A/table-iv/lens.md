# Eyepiece, 6 elements, 20 mm

- lens: US6166861A/table-iv
- source: US6166861A
- example: Table IV, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: not given
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle eyepiece lens". It has 6
elements with spherical surfaces only. The focal length is 20 mm, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 15.5 behind surface 12, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.275 | 5.2 | 1.58913 / 61.2 | element 1 |
| 2 | -20.446 | 2.151 | air |  |
| 3 | -24.758 | 2.393 | 1.71736 / 29.5 | element 2 |
| 4 | 35.532 | 0 | air |  |
| 5 | 35.532 | 8.337 | 1.58913 / 61.2 | element 3 |
| 6 | -29.873 | 0.515 | air |  |
| 7 | 61.318 | 4.693 | 1.58913 / 61.2 | element 4 |
| 8 | -88.652 | 0.515 | air |  |
| 9 | 23.412 | 7.052 | 1.58913 / 61.2 | element 5 |
| 10 | -51.48 | 0 | air |  |
| 11 | -51.48 | 1.544 | 1.64769 / 33.8 | element 6 |
| 12 | infinity | 14.008323 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | lens table of Table IV in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the image that the objective makes to the eye. The stop is the eye point: the
  eye relief of 15.5 mm is printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
