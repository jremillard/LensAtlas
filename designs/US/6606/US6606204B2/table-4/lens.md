# Zoom lens, 14 elements, 51.63 to 108.42 mm, f/3.65 to 4.65

- lens: US6606204B2/table-4
- source: US6606204B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 51.63 to 108.42
- f_number: 3.65 to 4.65
- half_field_deg: 60.01 to 60.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle three-group zoom lens". It
has 14 elements with spherical surfaces only. The focal length is 51.63 to 108.42 mm at f/3.65 to
4.65, with a half field of 60.01 to 60.03 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 51.63 | 3.65 | 60.011 | 52.9237 | 3.2003 | 60.029642 |
| 2 | 108.42 | 4.65 | 60.032 | 2.9856 | 40.1607 | 71.751571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.2444 | 3 | 1.805 / 47.5 | element 1 |
| 2 | 39.5761 | 9.1586 | air |  |
| 3 | 94.8163 | 3 | 1.805 / 47.5 | element 2 |
| 4 | 44.3033 | 11.2857 | air |  |
| 5 | -219.3904 | 3 | 1.72527 / 55.2 | element 3 |
| 6 | 101.3889 | 4.9416 | 1.805 / 24.8 | element 4 |
| 7 | 1040.431 | 0.1 | air |  |
| 8 | 59.4109 | 5.2968 | 1.80499 / 47.5 | element 5 |
| 9 | 125.1608 | d9 | air |  |
| 10 | 117.7123 | 4.2594 | 1.497 / 81.6 | element 6 |
| 11 | -92.5017 | 0.1 | air |  |
| 12 | 36.3382 | 7.3899 | 1.805 / 47.5 | element 7 |
| 13 | -86.1639 | 8.2119 | 1.805 / 42.3 | element 8 |
| 14 | 20.4156 | 6.6634 | 1.497 / 81.6 | element 9 |
| 15 | -263.3374 | 2.7 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | -64.582 | 3.1006 | 1.71828 / 29.1 | element 10 |
| 18 | -27.0318 | 11.9856 | 1.805 / 36.1 | element 11 |
| 19 | 59.5566 | 1.2548 | air |  |
| 20 | -723.4867 | 3.0531 | 1.805 / 47.5 | element 12 |
| 21 | -41.605 | d21 | air |  |
| 22 | -32.8432 | 2 | 1.55795 / 44.1 | element 13 |
| 23 | -139.9993 | 6.7543 | 1.73792 / 54.2 | element 14 |
| 24 | -38.399 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.63 | mm | 0.207 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 108.42 | mm | 0.434 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
