# Camera lens, 17 elements, 36 mm, f/3.57

- lens: US4576445A/example-3
- source: US4576445A
- example: Example 3, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 36 mm at f/3.57.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126 | 1.2 | 1.86074 / 23 | element 1 |
| 2 | 53.8 | 8.5 | 1.56883 / 56 | element 2 |
| 3 | -715 | 0.2 | air |  |
| 4 | 43.5 | 6.6 | 1.6935 / 53.8 | element 3 |
| 5 | 227.997 | 0.61 | air |  |
| 6 | 198 | 0.9 | 1.84042 / 43.3 | element 4 |
| 7 | 19.3 | 5 | air |  |
| 8 | 684.623 | 4.4 | 1.7847 / 26.1 | element 5 |
| 9 | -23.8 | 0.9 | 1.78797 / 47.5 | element 6 |
| 10 | 82.5 | 0.9 | air |  |
| 11 | 26 | 1.8 | 1.80518 / 25.4 | element 7 |
| 12 | 30.823 | 16.389 | air |  |
| 13 | -21.78 | 1 | 1.6935 / 53.8 | element 8 |
| 14 | 32.384 | 5.4 | 1.79631 / 41 | element 9 |
| 15 | -53.85 | 9.57 | air |  |
| 16 | 99.366 | 3.8 | 1.62041 / 60.4 | element 10 |
| 17 | -74.78 | 0.2 | air |  |
| 18 | 77.588 | 7.1 | 1.56384 / 60.8 | element 11 |
| 19 | -27.224 | 1 | 1.79504 / 28.6 | element 12 |
| 20 | -67.643 | 0.2 | air |  |
| 21 | 32.846 | 5.6 | 1.48749 / 70.2 | element 13 |
| 22 | -265.336 | 7.1 | air |  |
| 23 | -151.036 | 5.5 | 1.80454 / 39.6 | element 14 |
| 24 | 29.181 | 2.6 | air |  |
| 25 | 690.119 | 2.7 | 1.62041 / 60.4 | element 15 |
| 26 | -50.204 | 0.2 | air |  |
| 27 | 41.405 | 7.1 | 1.51118 / 50.9 | element 16 |
| 28 | -22.753 | 1 | 1.78797 / 47.5 | element 17 |
| 29 | -149.953 | 47.438296 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 47.438 | mm | 0.19 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
