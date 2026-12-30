# Zoom projection lens, 11 elements, 21.2 to 25.39 mm, f/2.38 to 2.67

- lens: US7733576B2/table-3
- source: US7733576B2
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.2 to 25.39
- f_number: 2.38 to 2.67
- half_field_deg: 27.77 to 23.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Two-group zoom projection lens and
projection display". It has 11 elements with spherical surfaces only. The focal length is 21.2 to
25.39 mm at f/2.38 to 2.67, with a half field of 27.77 to 23.59 degrees. The table gives 2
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

| position | focal length | F-number | half field (deg) | d10 | d22 | d24 |
|---|---|---|---|---|---|---|
| 1 | 21.2 | 2.38 | 27.775 | 7.99 | 33 | 0.449335 |
| 2 | 25.39 | 2.67 | 23.595 | 1.99 | 37.65 | 0.354747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.945 | 3.97 | 1.7725 / 49.6 | element 1 |
| 2 | 365.321 | 0.2 | air |  |
| 3 | 40.96 | 1.6 | 1.834 / 37.2 | element 2 |
| 4 | 14.89 | 6.04 | air |  |
| 5 | -79.416 | 1.26 | 1.713 / 53.9 | element 3 |
| 6 | 24.955 | 4.69 | air |  |
| 7 | 29.843 | 6.22 | 1.80518 / 25.4 | element 4 |
| 8 | -51.579 | 0.35 | air |  |
| 9 | -40.481 | 1.26 | 1.7552 / 27.5 | element 5 |
| 10 | 143.804 | d10 | air |  |
| 11 | 169.932 | 2.8 | 1.8061 / 40.9 | element 6 |
| 12 | -55.267 | 0.77 | air |  |
| 13 | 36.061 | 3.24 | 1.56883 / 56.3 | element 7 |
| 14 | -97.685 | 0.58 | air |  |
| 15 | -41.961 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | -152.983 | 12.59 | air |  |
| 17 | -70.177 | 2.1 | 1.80518 / 25.4 | element 9 |
| 18 | 39.554 | 0.66 | air |  |
| 19 | 222.909 | 2.7 | 1.713 / 53.9 | element 10 |
| 20 | -33.043 | 0.2 | air |  |
| 21 | 52.153 | 2.64 | 1.6968 / 55.5 | element 11 |
| 22 | -52.153 | d22 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.2 | mm | 0.0848 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 35.44 | mm | 0.142 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 25.39 | mm | 0.102 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
