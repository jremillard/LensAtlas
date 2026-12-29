# Zoom lens, 14 elements, 51.64 to 108.44 mm, f/3.65 to 4.65

- lens: US6606204B2/table-3
- source: US6606204B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 51.64 to 108.44
- f_number: 3.65 to 4.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle three-group zoom lens". It
has 14 elements with spherical surfaces only. The focal length is 51.64 to 108.44 mm at f/3.65 to
4.65. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 51.64 | 3.65 | not given | 53.078 | 3.2048 | 61.775401 |
| 2 | 108.44 | 4.65 | not given | 2.9739 | 41.2939 | 72.265624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.1249 | 3 | 1.805 / 26 | element 1 |
| 2 | 39.8395 | 8.3963 | air |  |
| 3 | 84.2402 | 3 | 1.805 / 47.5 | element 2 |
| 4 | 42.533 | 11.5874 | air |  |
| 5 | -242.2514 | 3 | 1.73059 / 54.9 | element 3 |
| 6 | 103.9802 | 4.2821 | 1.805 / 24.7 | element 4 |
| 7 | 424.1088 | 0.1 | air |  |
| 8 | 58.903 | 5.5391 | 1.805 / 29 | element 5 |
| 9 | 134.3582 | d9 | air |  |
| 10 | 88.6014 | 4.4444 | 1.497 / 81.6 | element 6 |
| 11 | -101.0786 | 0.1 | air |  |
| 12 | 41.4368 | 14.1381 | 1.805 / 25 | element 7 |
| 13 | -18.9028 | 1.4 | 1.80463 / 24.8 | element 8 |
| 14 | 24.5736 | 6.0238 | 1.497 / 81.6 | element 9 |
| 15 | -172.5263 | 2.7 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | -55.2122 | 3.8303 | 1.64685 / 33.8 | element 10 |
| 18 | -25.1686 | 10.9367 | 1.74861 / 38.9 | element 11 |
| 19 | 57.4286 | 1.4218 | air |  |
| 20 | -395.8947 | 3.1534 | 1.805 / 46.1 | element 12 |
| 21 | -39.1332 | d21 | air |  |
| 22 | -33.6172 | 2 | 1.56475 / 42.9 | element 13 |
| 23 | -115.6218 | 6.4529 | 1.72422 / 55.3 | element 14 |
| 24 | -38.1345 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.64 | mm | 0.207 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 108.44 | mm | 0.434 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
