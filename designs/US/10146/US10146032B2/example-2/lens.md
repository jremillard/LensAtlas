# Zoom lens, 22 elements, 19.57 to 63.62 mm, f/2.76

- lens: US10146032B2/example-2
- source: US10146032B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.57 to 63.62
- f_number: 2.76
- half_field_deg: 40.68 to 13.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 19.57 to 63.62 mm at f/2.76, with a half
field of 40.68 to 13.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 19.57 | 2.76 | 40.68 | 1.4 | 1 | 21.63 | 29.13 |
| 2 | 39.15 | 2.77 | 21.5 | 14.38 | 15.53 | 5.48 | 17.78 |
| 3 | 63.62 | 2.76 | 13.65 | 28.98 | 16.96 | 6.24 | 0.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.12413 | 2.79806 | 1.910823 / 35.25 | element 1 |
| 2 | 35.07661 | 17.28709 | air |  |
| 3 | -183.39794 | 2.40161 | 1.910823 / 35.25 | element 2 |
| 4 | 107.49859 | 11.78 | air |  |
| 5 | 73.82309 | 4.01156 | 1.829022 / 22.49 | element 3 |
| 6 | 129.79007 | 8.41294 | air |  |
| 7 | -379.10409 | 5.47577 | 1.43875 / 94.66 | element 4 |
| 8 | -105.28033 | 7.25239 | air |  |
| 9 | 147.66757 | 1.8008 | 1.69877 / 30.58 | element 5 |
| 10 | 47.2956 | 15.02239 | 1.535908 / 75.01 | element 6 |
| 11 | -88.60385 | 0.57336 | air |  |
| 12 | 86.40309 | 4.98403 | 1.818512 / 47.06 | element 7 |
| 13 | 796.84325 | d13 | air |  |
| 14 | 352.78425 | 2.69901 | 1.43875 / 94.66 | element 8 |
| 15 | -182.42589 | d15 | air |  |
| 16 | 61.59625 | 1.2166 | 2.000694 / 25.46 | element 9 |
| 17 | 28.56184 | 7.89061 | air |  |
| 18 | -42.20781 | 1.2166 | 1.592768 / 68.63 | element 10 |
| 19 | infinity | 1.00044 | air |  |
| 20 | infinity | 1.22766 | 1.439172 / 94.56 | element 11 |
| 21 | 46.4129 | 4.05038 | 1.824376 / 22.64 | element 12 |
| 22 | -246.34991 | d22 | air |  |
| 23 | -27.28239 | 1.2166 | 1.43875 / 94.66 | element 13 |
| 24 | -98.00172 | d24 | air |  |
| 25 | infinity | 1.55357 | air | stop |
| 26 | 192.5939 | 2.97629 | 1.846664 / 23.78 | element 14 |
| 27 | -118.91217 | 0.1991 | air |  |
| 28 | 27.67749 | 9.7178 | 1.43875 / 94.66 | element 15 |
| 29 | -40.21965 | 1.2166 | 1.953748 / 32.32 | element 16 |
| 30 | 162.10282 | 7.20507 | air |  |
| 31 | 231.94064 | 4.7009 | 1.80519 / 25.47 | element 17 |
| 32 | -50.21696 | 4.26655 | air |  |
| 33 | 34.33636 | 1.2166 | 1.953748 / 32.32 | element 18 |
| 34 | 17.98758 | 7.55513 | 1.696797 / 55.53 | element 19 |
| 35 | 143.89514 | 0.57607 | air |  |
| 36 | 125.04862 | 7.55378 | 1.43875 / 94.66 | element 20 |
| 37 | -21.83018 | 1.2166 | 1.85478 / 24.8 | element 21 |
| 38 | 47.27873 | 18.14463 | air |  |
| 39 | 108.2548 | 3.39991 | 1.8061 / 40.93 | element 22 |
| 40 | -172.52255 | 0 | air |  |
| 41 | infinity | 2.212 | 1.51633 / 64.14 |  |
| 42 | infinity | 23.52295 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.57 | mm | 0.0783 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 39.15 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 63.62 | mm | 0.254 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
