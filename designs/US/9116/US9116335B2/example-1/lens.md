# Zoom lens, 11 elements, 5.16 to 80.25 mm, f/3.2 to 5.7

- lens: US9116335B2/example-1
- source: US9116335B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 80.25
- f_number: 3.2 to 5.7
- half_field_deg: 33.48 to 2.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 6 aspheric surfaces. The focal length is 5.16 to 80.25
mm at f/3.2 to 5.7, with a half field of 33.48 to 2.76 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.2 | 33.48 | 0.26 | 21.41 | 7.86 | 6.12 |
| 2 | 27.77 | 4.7 | 7.94 | 18.88 | 3.22 | 6.62 | 15.91 |
| 3 | 80.25 | 5.7 | 2.76 | 28.84 | 0.12 | 24.49 | 6.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.203 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 31.937 | 2.9 | 1.497 / 81.5 | element 2 |
| 3 | 7050.531 | 0.2 | air |  |
| 4 | 27.745 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 95.755 | d5 | air |  |
| 6 | 63.64 | 0.65 | 1.6968 / 55.5 | element 4 |
| 7 | 7.016 | 3.9 | air |  |
| 8 | -18.939 | 0.5 | 1.48749 / 70.2 | element 5 |
| 9 | 8.13 | 0.2 | air |  |
| 10 | 7.244 | 1.9 | 1.6355 / 23.9 | element 6, asphere |
| 11 | 20.224 | d11 | air | asphere |
| 12 | 5.035 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 13 | 10.904 | 0.58 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 14.053 | 0.7 | 1.60737 / 27 | element 8, asphere |
| 16 | 5.364 | 0.6 | air | asphere |
| 17 | 7.564 | 1.4 | 1.51823 / 58.9 | element 9 |
| 18 | -490.347 | d18 | air |  |
| 19 | 18.981 | 1.85 | 1.7725 / 49.6 | element 10 |
| 20 | -23.994 | 0.5 | 1.80518 / 25.4 | element 11 |
| 21 | 151.56 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -0.170439 | -4.48101E-04 | 9.86364E-06 | -5.19319E-07 | 2.10602E-08 | -5.13815E-10 |
| 11 | -13.0221 | -1.37531E-04 | 1.15085E-06 | 2.02231E-07 | -6.22681E-09 | -1.31485E-10 |
| 12 | 0.400175 | -1.11147E-03 | -9.23126E-06 | 1.7688E-07 | -3.25275E-07 | 5.29989E-08 |
| 13 | -22.8521 | 2.76524E-04 | 3.56901E-05 | 1.02905E-05 | -1.38856E-06 | 1.77055E-07 |
| 15 | 2.26273 | 6.91787E-04 | 1.16931E-04 | -1.38331E-05 | 5.39652E-07 | 4.14911E-08 |
| 16 | 0.552854 | 2.52484E-03 | -6.59302E-05 | -2.37895E-06 | -1.08694E-06 | 8.35014E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 8.42 | mm | 0.0337 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 27.77 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 18.21 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 80.25 | mm | 0.321 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 8.35 | mm | 0.0401 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 7.90995), `bf_2` (calculated 17.6941), `bf_3` (calculated 7.81647). The patent means
  something else, or the number was misread.
