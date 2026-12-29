# Zoom lens, 10 elements, 100 to 153.76 mm, f/4.63 to 7.13

- lens: US6040948A/table-4
- source: US6040948A
- example: Table 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 153.76
- f_number: 4.63 to 7.13
- half_field_deg: 2.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens having a first
positive refracting lens group, a second positive refracting lens group and a third negative
refracting lens group". It has 10 elements with spherical surfaces only. The focal length is 100 to
153.76 mm at f/4.63 to 7.13, with a half field of 2.54 degrees. The table gives 2 positions.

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
| 1 | 100 | 4.63 | 2.54 | 3.53 | 18.04 | 19.229113 |
| 2 | 153.76 | 7.13 | not given | 5.3 | 1.79 | 70.339023 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.7484 | 5.73 | 1.71725 / 55.6 | element 1 |
| 2 | 173.96 | 3.44 | air |  |
| 3 | -99.7978 | 2.65 | 1.80501 / 45.2 | element 2 |
| 4 | 104.696 | 12.75 | air |  |
| 5 | -280.9465 | 4.07 | 1.485 / 65.1 | element 3 |
| 6 | -143.2412 | 0.55 | air |  |
| 7 | 51.8286 | 1.94 | 1.61868 / 36.1 | element 4 |
| 8 | 31.2293 | 0.36 | air |  |
| 9 | 36.1151 | 6.42 | 1.58776 / 61.5 | element 5 |
| 10 | -94.9104 | d10 | air |  |
| 11 | infinity | 5.13 | air | stop |
| 12 | 946.9778 | 9.69 | 1.62208 / 60.3 | element 6 |
| 13 | -188.4805 | d13 | air |  |
| 14 | -97.5346 | 8.47 | 1.61775 / 60.1 | element 7 |
| 15 | -34.2705 | 4.29 | air |  |
| 16 | -33.998 | 3.09 | 1.80502 / 47.4 | element 8 |
| 17 | -123.0461 | 8.02 | air |  |
| 18 | -35.0322 | 4.15 | 1.805 / 47.5 | element 9 |
| 19 | -105.804 | 0.18 | air |  |
| 20 | -147.2813 | 6.09 | 1.805 / 24.7 | element 10 |
| 21 | -91.7896 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 153.76 | mm | 0.615 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
