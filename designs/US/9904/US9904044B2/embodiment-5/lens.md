# Zoom lens, 17 elements, 13 to 39 mm, f/2.79 to 3

- lens: US9904044B2/embodiment-5
- source: US9904044B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13 to 39
- f_number: 2.79 to 3
- half_field_deg: 48.7 to 20.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 13 to 39 mm at
f/2.79 to 3, with a half field of 48.7 to 20.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d13 | d15 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.79 | 48.7 | 53.87 | 0.5 | 0.47 | 17.06 | 7.29 | 39.994135 |
| 2 | 25 | 2.86 | 30.63 | 19.3 | 15.3 | 20.23 | 12.48 | 11.87 | 39.999152 |
| 3 | 39 | 3 | 20.78 | 7.28 | 10.6 | 36.95 | 5.24 | 19.11 | 39.986305 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.308 | 2.8 | 1.696797 / 55.53 | element 1, asphere |
| 2 | 27.219 | 24.45 | air |  |
| 3 | -79.342 | 1.89 | 1.834807 / 42.71 | element 2 |
| 4 | 44.444 | 6.23 | air |  |
| 5 | 59.865 | 5.39 | 1.60342 / 38.03 | element 3 |
| 6 | 1100.405 | 1.12 | air |  |
| 7 | 223.596 | 6.06 | 1.670029 / 47.23 | element 4 |
| 8 | -66.545 | 0.98 | air |  |
| 9 | -16548.304 | 1.68 | 1.850259 / 32.27 | element 5 |
| 10 | 94.834 | d10 | air |  |
| 11 | 60.076 | 1.5 | 1.8 / 29.84 | element 6 |
| 12 | 36.337 | 8.61 | 1.51633 / 64.14 | element 7 |
| 13 | -98.591 | d13 | air |  |
| 14 | 58.909 | 5.63 | 1.43875 / 94.93 | element 8, asphere |
| 15 | -76.762 | d15 | air | asphere |
| 16 | infinity | 2.22 | air | stop |
| 17 | -50.435 | 1 | 1.696797 / 55.53 | element 9 |
| 18 | 24.837 | 3.23 | 1.805181 / 25.42 | element 10 |
| 19 | 1307.515 | 1.21 | air |  |
| 20 | -43.003 | 1 | 1.51633 / 64.14 | element 11 |
| 21 | 73.586 | d21 | air |  |
| 22 | 138.037 | 6.82 | 1.43875 / 94.93 | element 12 |
| 23 | -22.944 | 0.8 | 1.570989 / 50.8 | element 13 |
| 24 | -31.987 | d24 | air |  |
| 25 | 31.163 | 5.92 | 1.43875 / 94.93 | element 14 |
| 26 | -114.255 | 0.47 | air |  |
| 27 | 42.475 | 0.8 | 1.754998 / 52.32 | element 15 |
| 28 | 22.665 | 1.5 | air |  |
| 29 | 25.682 | 8.72 | 1.43875 / 94.93 | element 16 |
| 30 | -27.612 | 0.8 | 1.755199 / 27.51 | element 17 |
| 31 | -334.957 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.32755 | 1.67794E-06 | 5.55468E-10 | -1.45838E-12 | 1.2629E-15 | -3.79497E-19 |
| 14 | -0.414953 | -1.25538E-06 | 5.56134E-09 | -5.52273E-11 | 2.62913E-13 | -4.61916E-16 |
| 15 | -0.409299 | -5.64796E-07 | 3.69251E-09 | -3.42012E-11 | 1.85309E-13 | -3.60826E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
