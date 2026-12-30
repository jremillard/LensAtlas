# Zoom lens, 17 elements, 7.72 to 116.43 mm, f/1.84 to 2.31

- lens: US9329367B2/example-2
- source: US9329367B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 116.43
- f_number: 1.84 to 2.31
- half_field_deg: 24.83 to 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, camera, and portable information
terminal device". It has 17 elements with spherical surfaces only. The focal length is 7.72 to
116.43 mm at f/1.84 to 2.31, with a half field of 24.83 to 1.65 degrees. The table gives 3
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
| 1 | 7.72 | 1.84 | 24.83 | 1.5 | 62.085 | 1.4301 | 1.006304 |
| 2 | 30.01 | 1.84 | 6.4 | 41.8992 | 15.3473 | 7.7685 | 1.015308 |
| 3 | 116.43 | 2.31 | 1.65 | 60.7721 | 3.243 | 1 | 1.034829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2755.385 | 1.5 | 1.83481 / 42.72 | element 1 |
| 2 | 65.124 | 10.22 | 1.618 / 63.33 | element 2 |
| 3 | -390.892 | 0.5 | air |  |
| 4 | 81.069 | 8.21 | 1.43875 / 94.94 | element 3 |
| 5 | -347.095 | 0.5 | air |  |
| 6 | 60.658 | 6.34 | 1.43875 / 94.94 | element 4 |
| 7 | 270.216 | d7 | air |  |
| 8 | 104.691 | 1.5 | 1.90366 / 31.31 | element 5 |
| 9 | 18.314 | 3.84 | air |  |
| 10 | -121.299 | 1.5 | 1.713 / 53.87 | element 6 |
| 11 | 40.913 | 0.5 | air |  |
| 12 | 25.226 | 3.51 | 1.92286 / 18.9 | element 7 |
| 13 | -434.161 | 1.81 | air |  |
| 14 | -30.411 | 1.5 | 1.651 / 56.16 | element 8 |
| 15 | 71.954 | d15 | air |  |
| 16 | -26.109 | 1.5 | 1.53172 / 48.84 | element 9 |
| 17 | 38.776 | 1.75 | 1.92286 / 18.9 | element 10 |
| 18 | 80.811 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | air | stop |
| 22 | 547.592 | 3.08 | 1.497 / 81.54 | element 11 |
| 23 | -27.249 | 0.5 | air |  |
| 24 | 87.634 | 2.82 | 1.497 / 81.54 | element 12 |
| 25 | -43.831 | 0.5 | air |  |
| 26 | 28.785 | 4.21 | 1.497 / 81.54 | element 13 |
| 27 | -29.707 | 1.5 | 1.834 / 37.16 | element 14 |
| 28 | 112.292 | 1.36 | air |  |
| 29 | 16.508 | 3.16 | 1.43875 / 94.94 | element 15 |
| 30 | 46.203 | 9.92 | air |  |
| 31 | 18.96 | 3.13 | 1.72047 / 34.71 | element 16 |
| 32 | 9.5 | 5.34 | air |  |
| 33 | 14.05 | 3.19 | 1.48749 / 70.24 | element 17 |
| 34 | -55.232 | 11.11 | air |  |
| 35 | infinity | 2.7 | 1.49782 / 67 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30.01 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 116.43 | mm | 0.466 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
