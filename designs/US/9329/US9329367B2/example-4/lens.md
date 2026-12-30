# Zoom lens, 17 elements, 7.72 to 116.37 mm, f/1.83 to 2.36

- lens: US9329367B2/example-4
- source: US9329367B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 116.37
- f_number: 1.83 to 2.36
- half_field_deg: 25.08 to 1.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, camera, and portable information
terminal device". It has 17 elements with spherical surfaces only. The focal length is 7.72 to
116.37 mm at f/1.83 to 2.36, with a half field of 25.08 to 1.66 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d36 |
|---|---|---|---|---|---|---|---|
| 1 | 7.72 | 1.83 | 25.08 | 1.5018 | 58.3388 | 1.3712 | 1.004528 |
| 2 | 29.99 | 1.83 | 6.46 | 39.2885 | 14.3392 | 7.5889 | 1.031196 |
| 3 | 116.37 | 2.36 | 1.66 | 56.9863 | 3.2344 | 0.9869 | 1.029675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 624.428 | 1.49 | 1.8044 / 39.59 | element 1 |
| 2 | 67.11 | 9.99 | 1.603 / 65.44 | element 2 |
| 3 | -549.116 | 0.5 | air |  |
| 4 | 82.949 | 7.95 | 1.43875 / 94.94 | element 3 |
| 5 | -469.282 | 0.5 | air |  |
| 6 | 56.552 | 6.52 | 1.43875 / 94.94 | element 4 |
| 7 | 212.76 | d7 | air |  |
| 8 | 84.088 | 1.5 | 1.90366 / 31.31 | element 5 |
| 9 | 19.009 | 3.56 | air |  |
| 10 | -852.817 | 1.5 | 1.713 / 53.87 | element 6 |
| 11 | 27.202 | 0.5 | air |  |
| 12 | 21.459 | 3.65 | 1.92286 / 18.9 | element 7 |
| 13 | 391.905 | 2.13 | air |  |
| 14 | -27.469 | 1.5 | 1.6779 / 55.34 | element 8 |
| 15 | 62.406 | d15 | air |  |
| 16 | -24.606 | 1.5 | 1.51742 / 52.43 | element 9 |
| 17 | 37.679 | 1.73 | 1.92286 / 18.9 | element 10 |
| 18 | 75.113 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.89 | air | stop |
| 22 | 422.97 | 3.55 | 1.497 / 81.54 | element 11 |
| 23 | -25.264 | 0.5 | air |  |
| 24 | 67.778 | 2.72 | 1.43875 / 94.94 | element 12 |
| 25 | -54.771 | 0.5 | air |  |
| 26 | 32.1 | 4.16 | 1.497 / 81.54 | element 13 |
| 27 | -28.537 | 1.5 | 1.834 / 37.16 | element 14 |
| 28 | 185.88 | 1.23 | air |  |
| 29 | 17.232 | 3.37 | 1.43875 / 94.94 | element 15 |
| 30 | 58.559 | 9.93 | air |  |
| 31 | 18.863 | 3.19 | 1.72047 / 34.71 | element 16 |
| 32 | 9.483 | 6.1 | air |  |
| 33 | 13.34 | 3.55 | 1.48749 / 70.24 | element 17 |
| 34 | -57.498 | 11.1 | air |  |
| 35 | infinity | 2.7 | 1.49782 / 67 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 116.37 | mm | 0.465 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
