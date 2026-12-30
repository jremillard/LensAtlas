# Zoom projection lens, 12 elements, 21.15 to 25.33 mm, f/2.38 to 2.67

- lens: US7733576B2/table-2
- source: US7733576B2
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.15 to 25.33
- f_number: 2.38 to 2.67
- half_field_deg: 27.96 to 23.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Two-group zoom projection lens and
projection display". It has 12 elements with spherical surfaces only. The focal length is 21.15 to
25.33 mm at f/2.38 to 2.67, with a half field of 27.96 to 23.66 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d24 | d26 |
|---|---|---|---|---|---|---|
| 1 | 21.15 | 2.38 | 27.965 | 8.23 | 33 | 0.444487 |
| 2 | 25.33 | 2.67 | 23.66 | 1.96 | 37.66 | 0.34741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.336 | 3.57 | 1.7725 / 49.6 | element 1 |
| 2 | 831.593 | 0.2 | air |  |
| 3 | 39.814 | 1.44 | 1.8061 / 40.9 | element 2 |
| 4 | 14.811 | 5.65 | air |  |
| 5 | -91.273 | 1.26 | 1.713 / 53.9 | element 3 |
| 6 | 25.635 | 5.18 | air |  |
| 7 | 31.826 | 4.53 | 1.80518 / 25.4 | element 4 |
| 8 | -275.807 | 0.58 | air |  |
| 9 | -77.639 | 1.26 | 1.7552 / 27.5 | element 5 |
| 10 | 1421.383 | d10 | air |  |
| 11 | -748.693 | 2.15 | 1.7725 / 49.6 | element 6 |
| 12 | -66.416 | 0.2 | air |  |
| 13 | 74.493 | 2.15 | 1.801 / 35 | element 7 |
| 14 | -2736.302 | 0.8 | air |  |
| 15 | 45.232 | 3.06 | 1.56384 / 60.7 | element 8 |
| 16 | -76.845 | 0.39 | air |  |
| 17 | -45.186 | 1.09 | 1.84666 / 23.8 | element 9 |
| 18 | -245.645 | 12.49 | air |  |
| 19 | -79.877 | 2.75 | 1.80518 / 25.4 | element 10 |
| 20 | 39.608 | 0.64 | air |  |
| 21 | 208.768 | 2.71 | 1.713 / 53.9 | element 11 |
| 22 | -33.037 | 0.2 | air |  |
| 23 | 57.598 | 2.53 | 1.6968 / 55.5 | element 12 |
| 24 | -56.43 | d24 | air |  |
| 25 | infinity | 3 | 1.48749 / 70.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.15 | mm | 0.0846 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 35.44 | mm | 0.142 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 25.33 | mm | 0.101 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
