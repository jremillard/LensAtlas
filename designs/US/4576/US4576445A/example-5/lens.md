# Camera lens, 17 elements, 28.8 mm, f/4.05

- lens: US4576445A/example-5
- source: US4576445A
- example: Example 5, in text.md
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
| 1 | 115.6 | 1.1 | 1.90837 / 23.2 | element 1 |
| 2 | 55.9 | 9.8 | 1.5186 / 70.1 | element 2 |
| 3 | -334 | 0.2 | air |  |
| 4 | 39.185 | 5.9 | 1.7481 / 52.3 | element 3 |
| 5 | 147.595 | 0.437 | air |  |
| 6 | 134.5 | 0.8 | 1.90265 / 35.8 | element 4 |
| 7 | 16.7 | 4.6 | air |  |
| 8 | 280 | 4.3 | 1.80518 / 25.4 | element 5 |
| 9 | -22.4 | 0.8 | 1.77279 / 49.4 | element 6 |
| 10 | 43.05 | 0.2 | air |  |
| 11 | 24.52 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | 37.636 | 13.117 | air |  |
| 13 | -19.04 | 1 | 1.6935 / 53.8 | element 8 |
| 14 | 31 | 5.3 | 1.79631 / 41 | element 9 |
| 15 | -43.707 | 12.227 | air |  |
| 16 | 89.6 | 3.4 | 1.62041 / 60.4 | element 10 |
| 17 | -71.4 | 0.2 | air |  |
| 18 | 71.013 | 5.8 | 1.56384 / 60.8 | element 11 |
| 19 | -25.131 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -63.932 | 0.2 | air |  |
| 21 | 28.859 | 5.2 | 1.4645 / 65.8 | element 13 |
| 22 | -272.28 | 6.6 | air |  |
| 23 | -182.586 | 4.9 | 1.87739 / 38.1 | element 14 |
| 24 | 27.644 | 2.1 | air |  |
| 25 | 199.205 | 3.6 | 1.5186 / 70.1 | element 15 |
| 26 | -36.907 | 0.2 | air |  |
| 27 | 36.98 | 8 | 1.51118 / 50.9 | element 16 |
| 28 | -21.004 | 0.9 | 1.78797 / 47.5 | element 17 |
| 29 | -233.437 | 38.311196 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.312 | mm | 0.153 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
