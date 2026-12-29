# Wide-angle lens, 6 elements, 1.97 mm, f/9.2

- lens: US6252723B1/embodiment-9
- source: US6252723B1
- example: Embodiment 9, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 9.2
- half_field_deg: 64.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.97 mm at f/9.2, with a half field of
64.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.78 | element 1 |
| 2 | 1.0945 | 0.8692 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.62 | 1.514 / 75 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 2.1389 | 0.5 | 1.883 / 40.76 | element 2 |
| 8 | 1.0592 | 1.4605 | 1.6393 / 44.87 | element 3 |
| 9 | -2.1142 | 0.1 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | -59.6121 | 0.3 | 1.883 / 40.76 | element 4 |
| 12 | 3.8932 | 2.74757 | air |  |
| 13 | 4.3415 | 1.5693 | 1.7725 / 49.6 | element 5 |
| 14 | -2.1637 | 0.281 | 1.90135 / 31.55 | element 6 |
| 15 | -7.3937 | 3.4307 | air |  |
| 16 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.25 | 1.51633 / 64.14 |  |
| 18 | infinity | -0.234576 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 64.95 deg | 1.61 | mm | 0.0322 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
