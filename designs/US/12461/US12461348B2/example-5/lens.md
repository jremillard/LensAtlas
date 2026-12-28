# Zoom lens, 16 elements, 10.3 to 19.6 mm, f/4.08 to 4.12

- lens: US12461348B2/example-5
- source: US12461348B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 19.6
- f_number: 4.08 to 4.12
- half_field_deg: 61.86 to 47.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and 5 aspheric surfaces. The focal length is 10.3 to 19.6 mm at f/4.08
to 4.12, with a half field of 61.86 to 47.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d10 | d12 | d14 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.08 | 61.86 | 24.5 | 2.1 | 3.35 | 2.03 | 8.66 | 14.75 |
| 2 | 16 | 4.08 | 53.52 | 7.84 | 2.82 | 3.32 | 1.34 | 9.29 | 21.84 |
| 3 | 19.6 | 4.12 | 47.83 | 2.1 | 3.4 | 3.17 | 0.91 | 9.68 | 26.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.363 | 1.6 | 1.7645 / 49.1 | element 1, asphere |
| 2 | 15.487 | 6.54 | air | asphere |
| 3 | 27.28 | 1 | 2.0509 / 26.9 | element 2 |
| 4 | 18.536 | 6.7 | air |  |
| 5 | 32.793 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 17.362 | 10.47 | air |  |
| 7 | -34.26 | 0.8 | 1.43875 / 94.7 | element 4 |
| 8 | 34.586 | 3.94 | 1.90525 / 35 | element 5 |
| 9 | -201.854 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 51.209 | 1.5 | 1.673 / 38.3 | element 6 |
| 12 | -111.251 | d12 | air |  |
| 13 | -61.646 | 0.8 | 2.001 / 29.1 | element 7 |
| 14 | -204.214 | d14 | air |  |
| 15 | 19.146 | 0.5 | 2.0509 / 26.9 | element 8 |
| 16 | 10.112 | 4.75 | 1.8061 / 40.7 | element 9 |
| 17 | 152.402 | 0.35 | air |  |
| 18 | -367.791 | 0.5 | 1.91082 / 35.2 | element 10 |
| 19 | 11.324 | 2.84 | 1.89286 / 20.4 | element 11 |
| 20 | 31.987 | 0.1 | air |  |
| 21 | 17.704 | 4.27 | 1.43875 / 94.7 | element 12 |
| 22 | -54.171 | 0.1 | air | asphere |
| 23 | 18.96 | 0.5 | 2.0509 / 26.9 | element 13 |
| 24 | 11.5 | 8.01 | 1.43875 / 94.7 | element 14 |
| 25 | -21.312 | 0.49 | air |  |
| 26 | 21.333 | 1 | 1.83481 / 42.7 | element 15 |
| 27 | 16.304 | d27 | air |  |
| 28 | -24.186 | 1.2 | 1.854 / 40.4 | element 16, asphere |
| 29 | -41.948 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.44158E-06 | 2.17599E-08 | -4.81867E-11 | 6.22617E-14 | -4.40517E-17 | 1.1969E-20 |
| 2 | -0.872295 | 5.42531E-07 | 9.78315E-09 | 1.72802E-10 | -9.18661E-13 | 2.12915E-15 | -1.99953E-18 |
| 22 | 0 | 3.62847E-05 | -2.63477E-07 | 1.92638E-09 | -6.70834E-11 | 4.52971E-13 | 0 |
| 28 | 0 | 1.17855E-04 | -1.63605E-06 | 9.0068E-09 | -6.51152E-11 | 3.38027E-13 | 0 |
| 29 | 0 | 1.30738E-04 | -1.32589E-06 | 4.36587E-09 | -2.34452E-12 | 1.29797E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.75 | mm | 0.059 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.86 deg, position 1 | 19.26 | mm | 0.385 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.84 | mm | 0.0874 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 53.52 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.22 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 47.83 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 17.4496), `ih_2` (calculated 22.1366), `ih_3` (calculated
  22.6351): the printed height is that without distortion.
