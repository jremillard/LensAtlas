# Zoom lens, 10 elements, 100 to 153.81 mm, f/4.63 to 7.13

- lens: US6040948A/table-2
- source: US6040948A
- example: Table 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 153.81
- f_number: 4.63 to 7.13
- half_field_deg: 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens having a first
positive refracting lens group, a second positive refracting lens group and a third negative
refracting lens group". It has 10 elements with spherical surfaces only. The focal length is 100 to
153.81 mm at f/4.63 to 7.13, with a half field of 4.51 degrees. The table gives 2 positions.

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
| 1 | 100 | 4.63 | 4.51 | 2.66 | 20.34 | 19.51541 |
| 2 | 153.81 | 7.13 | not given | 5.31 | 2.06 | 72.729066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.9087 | 4.33 | 1.7315 / 51.7 | element 1 |
| 2 | 93.3683 | 4.41 | air |  |
| 3 | -69.0702 | 2.66 | 1.80501 / 47.4 | element 2 |
| 4 | 236.1169 | 10.73 | air |  |
| 5 | -509.007 | 4.07 | 1.485 / 65.4 | element 3 |
| 6 | -100.6244 | 0.18 | air |  |
| 7 | 49.6916 | 1.95 | 1.69285 / 31.9 | element 4 |
| 8 | 30.7467 | 0.38 | air |  |
| 9 | 34.8866 | 7.35 | 1.57556 / 59.9 | element 5 |
| 10 | -80.632 | d10 | air |  |
| 11 | infinity | 5.14 | air | stop |
| 12 | 410.5979 | 9.45 | 1.49556 / 65.1 | element 6 |
| 13 | -486.1689 | d13 | air |  |
| 14 | -105.8801 | 8.62 | 1.6655 / 52.7 | element 7 |
| 15 | -35.9059 | 4.2 | air |  |
| 16 | -34.1217 | 3.1 | 1.80501 / 47.4 | element 8 |
| 17 | -139.2947 | 7.9 | air |  |
| 18 | -37.5228 | 4.16 | 1.80317 / 47.6 | element 9 |
| 19 | -111.2683 | 0.18 | air |  |
| 20 | -142.8805 | 5.94 | 1.805 / 24.7 | element 10 |
| 21 | -92.3095 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 153.81 | mm | 0.615 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
