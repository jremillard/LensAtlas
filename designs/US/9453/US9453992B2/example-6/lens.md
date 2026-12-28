# Zoom lens, 17 elements, 3.7 to 315 mm, f/3.3 to 7.5

- lens: US9453992B2/example-6
- source: US9453992B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 315
- f_number: 3.3 to 7.5
- half_field_deg: 40.63 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 2 aspheric surfaces. The focal length is 3.7 to 315 mm at f/3.3 to
7.5, with a half field of 40.63 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 3.3 | 40.63 | 0.75 | 32.79 | 12.41 | 5.78 | 7.23 |
| 2 | 36.65 | 5.49 | 6.04 | 44.52 | 6.2 | 2.04 | 11.87 | 30.4 |
| 3 | 315 | 7.5 | 0.7 | 70.01 | 1.09 | 0.32 | 40.31 | 5.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.862 | 1.45 | 1.883 / 40.8 | element 1 |
| 2 | 51.095 | 5.4 | 1.497 / 81.5 | element 2 |
| 3 | 870.523 | 0.05 | air |  |
| 4 | 54.702 | 5 | 1.456 / 90.3 | element 3 |
| 5 | 752.199 | 0.05 | air |  |
| 6 | 73.662 | 2.7 | 1.59282 / 68.6 | element 4 |
| 7 | 191.888 | d7 | air |  |
| 8 | 282.966 | 0.75 | 1.883 / 40.8 | element 5 |
| 9 | 8.03 | 3.78 | air |  |
| 10 | 74.646 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 20.244 | 1.78 | air |  |
| 12 | -33.432 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 55.047 | 0.1 | air |  |
| 14 | 20.037 | 2 | 1.95906 / 17.5 | element 8 |
| 15 | -165.507 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 11.583 | 2.6 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -4502.227 | 1.99 | air | asphere |
| 19 | 15.088 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 10.931 | 0.34 | air |  |
| 21 | 17.086 | 0.6 | 2.0033 / 28.3 | element 11 |
| 22 | 10.789 | 2.3 | 1.497 / 81.5 | element 12 |
| 23 | -16.03 | 2.68 | air |  |
| 24 | 249.758 | 0.5 | 1.7859 / 44.2 | element 13 |
| 25 | 11 | 0.95 | 1.69895 / 30.1 | element 14 |
| 26 | 20.015 | d26 | air |  |
| 27 | 22.084 | 2.7 | 1.51823 / 58.9 | element 15 |
| 28 | -17.862 | 0.5 | 2.00069 / 25.5 | element 16 |
| 29 | -28.637 | d29 | air |  |
| 30 | 50 | 1.5 | 1.51633 / 64.1 | element 17 |
| 31 | infinity | 0.48 | air |  |
| 32 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -3.88321 | 2.42441E-04 | -2.97008E-06 |
| 18 | 0 | 6.64524E-05 | -1.47813E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from surface 31, plane plates counted as thickness / index | position 1 | 1.31 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 36.65 | mm | 0.147 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from surface 31, plane plates counted as thickness / index | position 2 | 1.31 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 315 | mm | 1.26 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from surface 31, plane plates counted as thickness / index | position 3 | 1.31 | mm | 0.158 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus, surface of the back focus.
- Back focus 1.31 is counted as an air length from surface 31, the plane rear face of the last lens.
- **Doubtful value** `bf_1` (calculated 1.31832): paraxial air length from surface 31 is 1.318
  against 1.31, probably rounding of the printed spacings.
