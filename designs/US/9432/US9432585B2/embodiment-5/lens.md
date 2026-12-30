# Zoom lens, 14 elements, 3.897 to 93.597 mm, f/1.63 to 3.53

- lens: US9432585B2/embodiment-5
- source: US9432585B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.897 to 93.597
- f_number: 1.63 to 3.53
- half_field_deg: 39.79 to 1.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 7 aspheric surfaces. The focal length is 3.897 to 93.597 mm at f/1.63 to 3.53, with a
half field of 39.79 to 1.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.897 | 1.631 | 39.79 | 0.9 | 55.014 | 14.003 | 3.845 | 1.736 |
| 2 | 19.091 | 2.819 | 9.2 | 33.753 | 22.161 | 3.501 | 8.819 | 7.263 |
| 3 | 93.597 | 3.533 | 1.91 | 52.914 | 3 | 3.5 | 8.438 | 7.645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.974 | 1.6 | 1.90366 / 31.32 | element 1 |
| 2 | 62.082 | 9.514 | 1.497 / 81.608 | element 2 |
| 3 | -753.562 | 0.15 | air |  |
| 4 | 64.365 | 7.151 | 1.59282 / 68.63 | element 3 |
| 5 | 728.586 | 0.15 | air |  |
| 6 | 68.285 | 3.863 | 1.8042 / 46.503 | element 4 |
| 7 | 142.916 | d7 | air |  |
| 8 | 150 | 1.2 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 12.454 | 7.384 | air | asphere |
| 10 | -16.84 | 0.6 | 1.881 / 40.14 | element 6 |
| 11 | -1526.825 | 0.5 | air |  |
| 12 | 81.09 | 3.695 | 1.92286 / 20.88 | element 7, asphere |
| 13 | -20.423 | 0.6 | 1.7725 / 49.624 | element 8 |
| 14 | -87.816 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.63 | 2.747 | 1.68893 / 31.161 | element 9, asphere |
| 17 | 31.156 | 6.22 | air | asphere |
| 18 | 34.396 | 0.5 | 1.92119 / 23.96 | element 10 |
| 19 | 15.679 | 1.5 | air |  |
| 20 | 19.209 | 3.983 | 1.4971 / 81.56 | element 11, asphere |
| 21 | -22.605 | 0.5 | 1.71736 / 29.5 | element 12 |
| 22 | -35.497 | d22 | air |  |
| 23 | 22.049 | 3.751 | 1.4971 / 81.56 | element 13, asphere |
| 24 | -19.111 | 0.5 | 1.58144 / 40.89 | element 14 |
| 25 | -57.146 | d25 | air |  |
| 26 | infinity | 2.345 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 17.2 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 7.71572E-06 | 8.73036E-08 | -7.87975E-10 | 2.1081E-12 |
| 9 | 0 | 1.50175E-06 | 2.96872E-08 | -8.68167E-11 | -2.72825E-12 |
| 12 | 0 | 4.90915E-06 | -3.93344E-07 | 4.38909E-09 | -2.06132E-11 |
| 16 | 0 | -3.53108E-05 | 5.39872E-07 | -9.18933E-09 | 2.65872E-11 |
| 17 | 0 | -2.66568E-05 | 8.1034E-07 | -1.3684E-08 | 5.59271E-11 |
| 20 | 0 | -3.40332E-05 | 8.72643E-08 | -1.62873E-09 | 3.8126E-12 |
| 23 | 0 | -4.21907E-06 | 1.93764E-07 | -4.33975E-09 | 3.50556E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.897 | mm | 0.0156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 19.091 | mm | 0.0764 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 93.597 | mm | 0.374 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
