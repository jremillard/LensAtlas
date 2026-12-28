# Zoom lens, 10 elements, 4.08 to 19.3 mm, f/3.6 to 5.18

- lens: US10126523B2/embodiment-1
- source: US10126523B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.08 to 19.3
- f_number: 3.6 to 5.18
- half_field_deg: 36.31 to 8.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 7 aspheric surfaces. The focal length is 4.08 to 19.3 mm at f/3.6
to 5.18, with a half field of 36.31 to 8.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.08 | 3.6 | 36.31 | 0.1 | 3.95 | 5.12 | 2.18 | 1.86 |
| 2 | 8.85 | 4.55 | 18.73 | 2.76 | 1.96 | 2.38 | 1.64 | 4.47 |
| 3 | 19.3 | 5.18 | 8.84 | 5.42 | 0.11 | 0.09 | 0.5 | 7.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99.892 | 0.4 | 2.00272 / 19.3 | element 1 |
| 2 | 18.713 | 0.55 | air |  |
| 3 | infinity | 6.2 | 1.91082 / 35.3 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 8.054 | 1.43 | 1.76802 / 49.2 | element 2, asphere |
| 6 | -19.295 | d6 | air | asphere |
| 7 | -170.899 | 0.3 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 5.226 | 0.57 | air | asphere |
| 9 | -6.546 | 0.3 | 1.883 / 40.8 | element 4 |
| 10 | 7.134 | 0.8 | 1.95906 / 17.5 | element 5 |
| 11 | -47.774 | d11 | air |  |
| 12 | 4.803 | 0.83 | 1.4971 / 81.6 | element 6, asphere |
| 13 | -42.872 | 0.1 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 8.216 | 2.5 | 1.6779 / 54.9 | element 7, asphere |
| 16 | -3.924 | 0.3 | 1.95906 / 17.5 | element 8 |
| 17 | -6.355 | d17 | air |  |
| 18 | -8.928 | 0.82 | 1.89286 / 20.4 | element 9 |
| 19 | -5.183 | 0.51 | air |  |
| 20 | -6.099 | 0.3 | 1.9027 / 31 | element 10 |
| 21 | 11.099 | d21 | air | asphere |
| 22 | infinity | 0.25 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.3192E-04 | -1.86372E-06 | 6.56316E-08 |
| 6 | 0 | 1.99857E-04 | 0 | 0 |
| 7 | 0 | 2.44291E-03 | 0 | 0 |
| 8 | 0 | 1.95529E-03 | 2.55004E-04 | 3.11313E-05 |
| 12 | 0 | -1.95797E-03 | 2.72581E-05 | 0 |
| 15 | 0 | -1.549E-03 | -4.33859E-06 | -4.46322E-06 |
| 21 | 0 | 3.00447E-03 | 8.15257E-05 | 1.7105E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.08 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.52 | mm | 0.0101 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.85 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.3 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.74 | mm | 0.031 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_3` (calculated 7.77914): printed BF is the printed last spacing plus the
  plate in air; the paraxial focus lies 0.02-0.04 mm beyond.
