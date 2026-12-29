# Camera lens, 17 elements, 28.8 mm, f/4.05

- lens: US4576445A/example-4
- source: US4576445A
- example: Example 4, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 4.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 28.8 mm at f/4.05.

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
| 1 | 120 | 1.1 | 1.86074 / 23 | element 1 |
| 2 | 56 | 9.8 | 1.5186 / 70.1 | element 2 |
| 3 | -335 | 0.2 | air |  |
| 4 | 39.38 | 5.9 | 1.7481 / 52.3 | element 3 |
| 5 | 145.652 | 0.347 | air |  |
| 6 | 133.863 | 0.8 | 1.90265 / 35.8 | element 4 |
| 7 | 16.68 | 4.6 | air |  |
| 8 | 250 | 4.3 | 1.80518 / 25.4 | element 5 |
| 9 | -22.4 | 0.8 | 1.77279 / 49.4 | element 6 |
| 10 | 43.787 | 0.2 | air |  |
| 11 | 24.096 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | 35.68 | 13.196 | air |  |
| 13 | -18.97 | 1 | 1.6935 / 53.8 | element 8 |
| 14 | 31 | 5.3 | 1.79631 / 41 | element 9 |
| 15 | -43.44 | 12.186 | air |  |
| 16 | 89.634 | 3.4 | 1.62041 / 60.3 | element 10 |
| 17 | -71.095 | 0.2 | air |  |
| 18 | 70.847 | 5.8 | 1.56384 / 60.8 | element 11 |
| 19 | -25.131 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -63.76 | 0.2 | air |  |
| 21 | 28.913 | 5.2 | 1.4645 / 65.8 | element 13 |
| 22 | -281.627 | 6.6 | air |  |
| 23 | -179.055 | 4.9 | 1.90265 / 35.8 | element 14 |
| 24 | 28.281 | 2.1 | air |  |
| 25 | 183 | 3.6 | 1.51454 / 54.6 | element 15 |
| 26 | -35.445 | 0.2 | air |  |
| 27 | 36.991 | 8 | 1.51118 / 50.9 | element 16 |
| 28 | -21.003 | 0.9 | 1.78797 / 47.5 | element 17 |
| 29 | -258.281 | 38.357492 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.357 | mm | 0.153 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
