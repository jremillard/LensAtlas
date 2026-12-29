# Zoom lens, 10 elements, 100 to 153.8 mm, f/4.63 to 7.13

- lens: US6040948A/table-5
- source: US6040948A
- example: Table 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 153.8
- f_number: 4.63 to 7.13
- half_field_deg: 2.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens having a first
positive refracting lens group, a second positive refracting lens group and a third negative
refracting lens group". It has 10 elements with spherical surfaces only. The focal length is 100 to
153.8 mm at f/4.63 to 7.13, with a half field of 2.99 degrees. The table gives 2 positions.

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
| 1 | 100 | 4.63 | 2.99 | 4.76 | 17.46 | 18.841948 |
| 2 | 153.8 | 7.13 | not given | 5.29 | 1.97 | 70.825217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.8739 | 4.69 | 1.713 / 53.9 | element 1 |
| 2 | 93.4123 | 5.06 | air |  |
| 3 | -70.3083 | 2.63 | 1.80236 / 46.7 | element 2 |
| 4 | 246.3973 | 10.31 | air |  |
| 5 | -487.5404 | 4.07 | 1.48749 / 70.4 | element 3 |
| 6 | -106.1721 | 0.18 | air |  |
| 7 | 49.149 | 1.9 | 1.64769 / 33.9 | element 4 |
| 8 | 30.2817 | 0.42 | air |  |
| 9 | 34.9311 | 7.81 | 1.56384 / 60.8 | element 5 |
| 10 | -82.5127 | d10 | air |  |
| 11 | infinity | 5.11 | air | stop |
| 12 | 290.1405 | 9.49 | 1.48749 / 70.4 | element 6 |
| 13 | -290.1405 | d13 | air |  |
| 14 | -98.7423 | 8.15 | 1.6485 / 53 | element 7 |
| 15 | -35.0651 | 4.48 | air |  |
| 16 | -33.1503 | 3.05 | 1.80236 / 46.7 | element 8 |
| 17 | -163.3521 | 8.41 | air |  |
| 18 | -37.3695 | 4.11 | 1.80236 / 46.7 | element 9 |
| 19 | -111.093 | 0.18 | air |  |
| 20 | -147.2812 | 5.96 | 1.80517 / 25.5 | element 10 |
| 21 | -85.4218 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 153.8 | mm | 0.615 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
