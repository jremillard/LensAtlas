# Zoom lens, 17 elements, 7.72 to 116.38 mm, f/1.85 to 2.33

- lens: US9329367B2/example-1
- source: US9329367B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 116.38
- f_number: 1.85 to 2.33
- half_field_deg: 24.87 to 1.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, camera, and portable information
terminal device". It has 17 elements with spherical surfaces only. The focal length is 7.72 to
116.38 mm at f/1.85 to 2.33, with a half field of 24.87 to 1.67 degrees. The table gives 3
positions.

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
| 1 | 7.72 | 1.85 | 24.87 | 1.5058 | 68.739 | 1.8427 | 0.999638 |
| 2 | 30 | 1.85 | 6.44 | 46.2454 | 19.5171 | 6.3371 | 1.022741 |
| 3 | 116.38 | 2.33 | 1.67 | 67.5138 | 3.5886 | 0.9995 | 1.005547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5574.748 | 1.45 | 1.83481 / 42.72 | element 1 |
| 2 | 71.981 | 9.69 | 1.603 / 65.44 | element 2 |
| 3 | -369.658 | 0.5 | air |  |
| 4 | 84.831 | 7.76 | 1.43875 / 94.94 | element 3 |
| 5 | -488.643 | 0.5 | air |  |
| 6 | 69.369 | 5.84 | 1.497 / 81.54 | element 4 |
| 7 | 278.985 | d7 | air |  |
| 8 | 124.541 | 1.2 | 1.90366 / 31.31 | element 5 |
| 9 | 16.678 | 4.64 | air |  |
| 10 | -76.305 | 1.2 | 1.58144 / 40.75 | element 6 |
| 11 | 112.282 | 0.5 | air |  |
| 12 | 23.666 | 2.59 | 1.92286 / 18.9 | element 7 |
| 13 | 210.594 | 1.55 | air |  |
| 14 | -62.644 | 1.2 | 1.651 / 56.16 | element 8 |
| 15 | 40.928 | d15 | air |  |
| 16 | -25.994 | 1.2 | 1.60562 / 43.71 | element 9 |
| 17 | 32.909 | 1.94 | 1.92286 / 18.9 | element 10 |
| 18 | 78.086 | d18 | air |  |
| 19 | infinity | 0.5 | air | stop |
| 20 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | 15968.756 | 3.01 | 1.497 / 81.54 | element 11 |
| 23 | -28.638 | 0.5 | air |  |
| 24 | 67.715 | 3.23 | 1.497 / 81.54 | element 12 |
| 25 | -40.576 | 0.5 | air |  |
| 26 | 31.655 | 4.33 | 1.497 / 81.54 | element 13 |
| 27 | -30.003 | 1.2 | 1.834 / 37.16 | element 14 |
| 28 | 175.368 | 1.25 | air |  |
| 29 | 16.877 | 3.07 | 1.497 / 81.54 | element 15 |
| 30 | 46.081 | 11.49 | air |  |
| 31 | 20.838 | 2.1 | 1.72047 / 34.71 | element 16 |
| 32 | 8.912 | 5.44 | air |  |
| 33 | 12.096 | 3.48 | 1.497 / 81.54 | element 17 |
| 34 | -76.518 | 11.11 | air |  |
| 35 | infinity | 2.7 | 1.49782 / 67 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 116.38 | mm | 0.466 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
