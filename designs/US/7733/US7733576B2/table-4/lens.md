# Zoom projection lens, 10 elements, 21.2 to 25.39 mm, f/2.41 to 2.67

- lens: US7733576B2/table-4
- source: US7733576B2
- example: Table 4, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.2 to 25.39
- f_number: 2.41 to 2.67
- half_field_deg: 27.79 to 23.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Two-group zoom projection lens and
projection display". It has 10 elements with spherical surfaces only. The focal length is 21.2 to
25.39 mm at f/2.41 to 2.67, with a half field of 27.79 to 23.61 degrees. The table gives 2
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

| position | focal length | F-number | half field (deg) | d8 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 21.2 | 2.41 | 27.785 | 9.12 | 33 | 0.456575 |
| 2 | 25.39 | 2.67 | 23.61 | 2 | 37.54 | 0.350644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.19 | 3.01 | 1.7725 / 49.6 | element 1 |
| 2 | -392.957 | 0.45 | air |  |
| 3 | 43.13 | 1.6 | 1.834 / 37.2 | element 2 |
| 4 | 16.59 | 5.1 | air |  |
| 5 | -118.627 | 1.26 | 1.713 / 53.9 | element 3 |
| 6 | 24.954 | 6.94 | air |  |
| 7 | 35.081 | 4.5 | 1.80518 / 25.4 | element 4 |
| 8 | 148.963 | d8 | air |  |
| 9 | 83.681 | 2.79 | 1.8061 / 40.9 | element 5 |
| 10 | -83.681 | 4.14 | air |  |
| 11 | 35.068 | 3.15 | 1.56883 / 56.3 | element 6 |
| 12 | -126.972 | 0.51 | air |  |
| 13 | -46.068 | 1.06 | 1.84666 / 23.8 | element 7 |
| 14 | -278.791 | 12.25 | air |  |
| 15 | -87.24 | 0.99 | 1.80518 / 25.4 | element 8 |
| 16 | 36.812 | 0.66 | air |  |
| 17 | 158.33 | 2.75 | 1.713 / 53.9 | element 9 |
| 18 | -33.385 | 0.2 | air |  |
| 19 | 58.777 | 2.49 | 1.6968 / 55.5 | element 10 |
| 20 | -58.777 | d20 | air |  |
| 21 | infinity | 3 | 1.48749 / 70.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.2 | mm | 0.0848 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 35.44 | mm | 0.142 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 25.39 | mm | 0.102 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
