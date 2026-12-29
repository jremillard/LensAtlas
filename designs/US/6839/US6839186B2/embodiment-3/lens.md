# Camera lens, 7 elements, 99.2 mm

- lens: US6839186B2/embodiment-3
- source: US6839186B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large numerical aperture objective
lens and night vision optical device using the same". It has 7 elements with spherical surfaces
only. The focal length is 99.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.632 | 10.65 | 1.517 / 64.2 | element 1 |
| 2 | 201.86 | 0.46 | air |  |
| 3 | 51.685 | 9.65 | 1.517 / 64.2 | element 2 |
| 4 | 165.13 | 0.46 | air |  |
| 5 | 38.682 | 3.24 | 1.785 / 25.7 | element 3 |
| 6 | 28.037 | 10.65 | 1.623 / 56.9 | element 4 |
| 7 | 53.545 | 4.02 | air |  |
| 8 | 262.46 | 2.78 | 1.762 / 26.6 | element 5 |
| 9 | 24.065 | 53.69 | air |  |
| 10 | 20.144 | 8.12 | 1.72 / 50.3 | element 6 |
| 11 | -74.321 | 3.24 | 1.648 / 33.8 | element 7 |
| 12 | 30.127 | 2.31 | air |  |
| 13 | infinity | 5.05 | 1.487 / 70.4 |  |
| 14 | infinity | 6.052759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.2 | mm | 0.397 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
