# Zoom lens, 11 elements, 4.73 to 79.39 mm, f/3.29 to 6.08

- lens: US9116335B2/example-4
- source: US9116335B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.73 to 79.39
- f_number: 3.29 to 6.08
- half_field_deg: 35.79 to 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 5 aspheric surfaces. The focal length is 4.73 to 79.39
mm at f/3.29 to 6.08, with a half field of 35.79 to 2.79 degrees. The table gives 3 positions.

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
| 1 | 4.73 | 3.29 | 35.79 | 0.95 | 22 | 5.39 | 5.25 |
| 2 | 25.51 | 4.68 | 8.64 | 19.58 | 3.81 | 6.27 | 12.92 |
| 3 | 79.39 | 6.08 | 2.79 | 29.53 | 0.7 | 25.18 | 2.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.869 | 0.6 | 1.85478 / 24.8 | element 1 |
| 2 | 26.442 | 2.95 | 1.497 / 81.5 | element 2 |
| 3 | 160.46 | 0.2 | air |  |
| 4 | 30.623 | 2.1 | 1.6968 / 55.5 | element 3 |
| 5 | 158.033 | d5 | air |  |
| 6 | -28.071 | 0.6 | 1.5311 / 55.9 | element 4, asphere |
| 7 | 6.124 | 4.39 | air | asphere |
| 8 | -67.086 | 0.5 | 1.72916 / 54.7 | element 5 |
| 9 | 21.276 | 0.2 | air |  |
| 10 | 10.719 | 1.15 | 1.92286 / 18.9 | element 6 |
| 11 | 16.641 | d11 | air |  |
| 12 | 3.665 | 1.1 | 1.55332 / 71.7 | element 7, asphere |
| 13 | 4.258 | 0.8 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 5.816 | 0.7 | 1.8 / 29.8 | element 8 |
| 16 | 3.786 | 0.4 | air |  |
| 17 | 5.125 | 1.1 | 1.5311 / 55.9 | element 9, asphere |
| 18 | -315.545 | d18 | air | asphere |
| 19 | 29.872 | 1.65 | 1.7725 / 49.6 | element 10 |
| 20 | -8.437 | 0.3 | 1.80518 / 25.4 | element 11 |
| 21 | -63.726 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 3.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -46.8248 | 9.60704E-05 | 1.28596E-06 | -3.56499E-08 | 1.19549E-10 | 6.58136E-13 |
| 7 | -0.440854 | 4.30239E-04 | 4.76441E-06 | 2.85714E-07 | 2.06561E-08 | -6.12536E-10 |
| 12 | -0.254296 | -1.2204E-04 | 3.42432E-05 | 1.02144E-06 | -1.09929E-07 | 2.40967E-08 |
| 17 | -0.365424 | 1.43352E-03 | -1.16264E-04 | 7.55215E-06 | -2.86315E-06 | -9.08714E-07 |
| 18 | -75322 | 7.9725E-04 | -2.75252E-05 | 1.2332E-05 | -8.68427E-06 | -1.26292E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.73 | mm | 0.0189 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 10.03 | mm | 0.0401 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 25.51 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 17.69 | mm | 0.0708 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 79.39 | mm | 0.318 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 6.78 | mm | 0.0397 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 9.51054), `bf_2` (calculated 17.175), `bf_3` (calculated 6.29288). The patent means
  something else, or the number was misread.
