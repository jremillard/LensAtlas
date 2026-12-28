# Zoom lens, 16 elements, 10.33 to 19.39 mm, f/4.08 to 4.12

- lens: US12461348B2/example-1
- source: US12461348B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.33 to 19.39
- f_number: 4.08 to 4.12
- half_field_deg: 61.36 to 48.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and 5 aspheric surfaces. The focal length is 10.33 to 19.39 mm at
f/4.08 to 4.12, with a half field of 61.36 to 48.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10.33 | 4.08 | 61.36 | 24.06 | 3.18 | 4.97 | 3.36 |
| 2 | 15 | 4.08 | 55.26 | 9.31 | 3.92 | 4.23 | 11.64 |
| 3 | 19.39 | 4.12 | 48.13 | 2.42 | 3.78 | 4.37 | 19.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37 | 3 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 17.814 | 12.2 | air | asphere |
| 3 | 52.582 | 1.23 | 1.91082 / 35.2 | element 2 |
| 4 | 17.849 | 5.54 | air |  |
| 5 | 30.037 | 1.15 | 1.59282 / 68.6 | element 3 |
| 6 | 18.728 | 9.86 | air |  |
| 7 | -28.561 | 1.1 | 1.43875 / 94.7 | element 4 |
| 8 | 33.065 | 4.99 | 1.883 / 40.8 | element 5 |
| 9 | -88.917 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 76.538 | 1.86 | 1.72047 / 34.7 | element 6 |
| 12 | -170.686 | d12 | air |  |
| 13 | 21.236 | 0.69 | 1.8081 / 22.8 | element 7 |
| 14 | 10.223 | 4.67 | 1.673 / 38.3 | element 8 |
| 15 | 101.506 | 0.8 | air |  |
| 16 | -48.763 | 0.55 | 1.883 / 40.8 | element 9 |
| 17 | 13.497 | 2.73 | 1.92286 / 20.9 | element 10 |
| 18 | 39.963 | 0.35 | air |  |
| 19 | 19.54 | 5.55 | 1.497 / 81.5 | element 11 |
| 20 | -31.043 | 0.15 | air | asphere |
| 21 | 18.566 | 0.64 | 2.0509 / 26.9 | element 12 |
| 22 | 11.089 | 7.99 | 1.497 / 81.5 | element 13 |
| 23 | -43.632 | 0.35 | air |  |
| 24 | 22.204 | 0.9 | 1.883 / 40.8 | element 14 |
| 25 | 16.576 | 5.56 | air |  |
| 26 | -26.667 | 1.9 | 1.854 / 40.4 | element 15, asphere |
| 27 | -55.445 | d27 | air | asphere |
| 28 | -497.495 | 7.36 | 1.497 / 81.5 | element 16 |
| 29 | -33.423 | 12.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.59429E-06 | -2.61399E-08 | 5.21697E-11 | -5.59197E-14 | 3.27515E-17 | -8.57311E-21 |
| 2 | -0.876022 | 9.21103E-06 | -3.58438E-08 | -4.52147E-11 | 2.92832E-13 | -4.25258E-16 | 2.03592E-19 |
| 20 | 0 | 2.45229E-05 | -3.72036E-08 | -1.088E-09 | 1.0397E-11 | -1.91023E-14 | 0 |
| 26 | 0 | 1.66615E-04 | -1.90317E-06 | 1.2323E-08 | -9.41453E-11 | 4.39584E-13 | 0 |
| 27 | 0 | 1.69532E-04 | -1.38711E-06 | 4.53596E-09 | -6.87436E-12 | 2.41668E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.33 | mm | 0.0413 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.13 | mm | 0.0485 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.36 deg, position 1 | 18.92 | mm | 0.378 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.13 | mm | 0.0485 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 55.26 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.39 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.13 | mm | 0.0485 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 48.13 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `bf_1` (calculated 12.054), `bf_2` (calculated 12.0207), `bf_3` (calculated
  11.9804): the printed surfaces 13-27 give group 3 f=49.32, not the printed 49.46, so the paraxial
  focus is 12.05/12.02/11.98 against BF 12.13; rows match the table.
- **Doubtful values** `ih_1` (calculated 16.956), `ih_2` (calculated 21.0137): the printed height is
  that without distortion.
