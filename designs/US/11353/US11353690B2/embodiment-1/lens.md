# Zoom lens, 14 elements, 24.73 to 67.9 mm, f/4.12

- lens: US11353690B2/embodiment-1
- source: US11353690B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.73 to 67.9
- f_number: 4.12
- half_field_deg: 41.19 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 24.73 to 67.9
mm at f/4.12, with a half field of 41.19 to 17.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.73 | 4.12 | 41.19 | 47.21 | 2.31 | 3.04 | 5.66 | 1 | 17.980981 |
| 2 | 40.97 | 4.12 | 27.84 | 20.08 | 3.62 | 4.66 | 13.51 | 4.31 | 23.541845 |
| 3 | 67.9 | 4.12 | 17.67 | 1.87 | 7.27 | 9.73 | 20.32 | 2.35 | 49.539663 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.266 | 2.39 | 1.64 / 60.1 | element 1 |
| 2 | 29.107 | 9.86 | air |  |
| 3 | 264.535 | 2 | 1.741 / 52.6 | element 2 |
| 4 | 32.81 | 3.47 | 1.8081 / 22.8 | element 3 |
| 5 | 46.34 | d5 | air |  |
| 6 | 25.785 | 1.42 | 1.874 / 35.3 | element 4, asphere |
| 7 | 14.338 | 8.1 | 1.816 / 46.6 | element 5 |
| 8 | 1007.907 | 0.1 | air |  |
| 9 | 30.438 | 1.96 | 1.8515 / 40.8 | element 6 |
| 10 | 74.386 | d10 | air |  |
| 11 | 132.839 | 1.02 | 1.62004 / 36.3 | element 7 |
| 12 | 10.991 | 0.96 | air | asphere |
| 13 | 11.082 | 1.41 | 1.5927 / 35.3 | element 8 |
| 14 | 13.218 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 23.347 | 1.99 | 1.43875 / 94.9 | element 9 |
| 17 | 144.378 | 6.81 | air |  |
| 18 | -32.719 | 1.12 | 1.741 / 52.6 | element 10 |
| 19 | 30.669 | 5.87 | 1.43875 / 94.9 | element 11 |
| 20 | -16.279 | d20 | air |  |
| 21 | 40.424 | 6.49 | 1.59522 / 67.7 | element 12 |
| 22 | -79.771 | d22 | air |  |
| 23 | 133.562 | 1.09 | 1.734 / 51.5 | element 13 |
| 24 | 24.165 | 8.11 | air |  |
| 25 | 56.743 | 4.14 | 1.874 / 35.3 | element 14 |
| 26 | 536.125 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -9.86288E-07 | -7.24709E-09 | 1.518E-11 | -2.49306E-14 |
| 12 | 0 | 1.82796E-05 | -1.00088E-08 | 3.63703E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.73 | mm | 0.0989 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18 | mm | 0.072 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 40.97 | mm | 0.164 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.52 | mm | 0.0941 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.52 | mm | 0.198 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
