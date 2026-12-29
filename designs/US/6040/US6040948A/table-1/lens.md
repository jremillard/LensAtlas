# Zoom lens, 10 elements, 100 to 153.8 mm, f/4.63 to 7.13

- lens: US6040948A/table-1
- source: US6040948A
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 153.8
- f_number: 4.63 to 7.13
- half_field_deg: 2.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens having a first
positive refracting lens group, a second positive refracting lens group and a third negative
refracting lens group". It has 10 elements with spherical surfaces only. The focal length is 100 to
153.8 mm at f/4.63 to 7.13, with a half field of 2.51 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.63 | 2.51 | 3.1 | 22.26 | 19.109662 |
| 2 | 153.8 | 7.13 | not given | 5.31 | 2.19 | 72.424624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.7343 | 4.17 | 1.75281 / 52.7 | element 1 |
| 2 | 94.0155 | 4.73 | air |  |
| 3 | -64.4647 | 2.66 | 1.70465 / 47.4 | element 2 |
| 4 | 283.7263 | 9.51 | air |  |
| 5 | -280.7411 | 4.07 | 1.51047 / 64 | element 3 |
| 6 | -109.3292 | 0.18 | air |  |
| 7 | 55.503 | 1.98 | 1.64465 / 34.7 | element 4 |
| 8 | 32.1745 | 0.29 | air |  |
| 9 | 35.5499 | 7.79 | 1.48951 / 64.9 | element 5 |
| 10 | -66.8 | d10 | air |  |
| 11 | infinity | 5.7 | air | stop |
| 12 | 177.0088 | 9.31 | 1.64796 / 55.5 | element 6 |
| 13 | -1922.5486 | d13 | air |  |
| 14 | -111.1019 | 9.2 | 1.49383 / 63.3 | element 7 |
| 15 | -36.7569 | 4.68 | air |  |
| 16 | -38.2637 | 3.1 | 1.49835 / 65 | element 8 |
| 17 | -162.2179 | 8.32 | air |  |
| 18 | -38.5418 | 4.16 | 1.80501 / 47.5 | element 9 |
| 19 | -155.5066 | 0.22 | air |  |
| 20 | -147.5118 | 4.71 | 1.80144 / 24.9 | element 10 |
| 21 | -110.6366 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 153.8 | mm | 0.615 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
