# Zoom lens, 17 elements, 7.72 to 116.38 mm, f/1.8 to 2.42

- lens: US9329367B2/example-3
- source: US9329367B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 116.38
- f_number: 1.8 to 2.42
- half_field_deg: 24.54 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, camera, and portable information
terminal device". It has 17 elements with spherical surfaces only. The focal length is 7.72 to
116.38 mm at f/1.8 to 2.42, with a half field of 24.54 to 1.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d36 |
|---|---|---|---|---|---|---|---|
| 1 | 7.72 | 1.8 | 24.54 | 1.5 | 61.478 | 4.3866 | 1.006866 |
| 2 | 29.99 | 1.8 | 6.36 | 43.4336 | 13.9118 | 10.0193 | 1.017485 |
| 3 | 116.38 | 2.42 | 1.64 | 63.0226 | 3.3433 | 0.9996 | 1.062428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1306.363 | 1.5 | 1.816 / 46.62 | element 1 |
| 2 | 58.982 | 10.92 | 1.603 / 65.44 | element 2 |
| 3 | -312.631 | 0.5 | air |  |
| 4 | 73.414 | 8.98 | 1.43875 / 94.94 | element 3 |
| 5 | -248.332 | 0.5 | air |  |
| 6 | 63.005 | 5.82 | 1.43875 / 94.94 | element 4 |
| 7 | 238.282 | d7 | air |  |
| 8 | 187.445 | 1.5 | 1.90366 / 31.31 | element 5 |
| 9 | 17.209 | 4.05 | air |  |
| 10 | -111.857 | 1.5 | 1.713 / 53.87 | element 6 |
| 11 | 58.598 | 0.5 | air |  |
| 12 | 26.872 | 3.49 | 1.92286 / 18.9 | element 7 |
| 13 | -617.733 | 1.38 | air |  |
| 14 | -48.744 | 1.5 | 1.651 / 56.16 | element 8 |
| 15 | 80.507 | d15 | air |  |
| 16 | -25.22 | 1.5 | 1.51742 / 52.43 | element 9 |
| 17 | 40.077 | 1.68 | 1.92286 / 18.9 | element 10 |
| 18 | 81.584 | d18 | air |  |
| 19 | infinity | 0.5 | air | stop |
| 20 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | 355.526 | 3.34 | 1.497 / 81.54 | element 11 |
| 23 | -25.697 | 0.5 | air |  |
| 24 | 59.839 | 2.75 | 1.43875 / 94.94 | element 12 |
| 25 | -62.483 | 0.5 | air |  |
| 26 | 30.174 | 4.22 | 1.497 / 81.54 | element 13 |
| 27 | -28.556 | 1.5 | 1.834 / 37.16 | element 14 |
| 28 | 124.014 | 1.32 | air |  |
| 29 | 16.661 | 3.13 | 1.43875 / 94.94 | element 15 |
| 30 | 56.477 | 8.77 | air |  |
| 31 | 16.873 | 3.51 | 1.72047 / 34.71 | element 16 |
| 32 | 9.265 | 3.81 | air |  |
| 33 | 21.288 | 2.38 | 1.48749 / 70.24 | element 17 |
| 34 | -47.778 | 11.1 | air |  |
| 35 | infinity | 2.7 | 1.49782 / 67 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 116.38 | mm | 0.466 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
