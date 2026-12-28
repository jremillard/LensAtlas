# Zoom lens, 18 elements, 11.15 to 217.27 mm, f/4.12 to 4.84

- lens: US10197780B2/data-2
- source: US10197780B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.15 to 217.27
- f_number: 4.12 to 4.84
- half_field_deg: 34.15 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 11.15 to 217.27
mm at f/4.12 to 4.84, with a half field of 34.15 to 1.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.15 | 4.12 | 34.15 | 0.95 | 8.94 | 37.01 | 0.49 | 17.99 |
| 2 | 55.61 | 4.63 | 7.37 | 25.36 | 9.37 | 12.17 | 13.37 | 5.11 |
| 3 | 217.27 | 4.84 | 1.95 | 35.82 | 8.97 | 2.11 | 11.29 | 7.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.907 | 2 | 1.9165 / 31.6 | element 1 |
| 2 | 56.01 | 8.82 | 1.497 / 81.5 | element 2 |
| 3 | -339.631 | 0.17 | air |  |
| 4 | 52.073 | 5.63 | 1.497 / 81.5 | element 3 |
| 5 | 390.752 | 0.17 | air |  |
| 6 | 41.702 | 4.74 | 1.53775 / 74.7 | element 4 |
| 7 | 120.887 | d7 | air |  |
| 8 | 259.396 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 10.961 | 7.56 | air |  |
| 10 | -23.977 | 0.69 | 1.48749 / 70.2 | element 6, asphere |
| 11 | 35.396 | 0.51 | air | asphere |
| 12 | 46.043 | 3.04 | 1.95906 / 17.5 | element 7 |
| 13 | -41.114 | d13 | air |  |
| 14 | -21.075 | 0.59 | 1.9165 / 31.6 | element 8 |
| 15 | -221.424 | d15 | air |  |
| 16 | infinity | 1.08 | air | stop |
| 17 | 12.649 | 3.29 | 1.58573 / 59.7 | element 9, asphere |
| 18 | -858.606 | 0.37 | air | asphere |
| 19 | 16.8 | 0.84 | 1.95375 / 32.3 | element 10 |
| 20 | 11.63 | 0.5 | air |  |
| 21 | 14.196 | 3.5 | 1.43875 / 94.9 | element 11 |
| 22 | -40.634 | 0.51 | air |  |
| 23 | 35.036 | 0.6 | 1.883 / 40.8 | element 12 |
| 24 | 9.382 | 3.63 | 1.51742 / 52.4 | element 13 |
| 25 | -61.262 | d25 | air |  |
| 26 | 45.161 | 1.15 | 1.92286 / 18.9 | element 14 |
| 27 | -68.589 | 0.6 | 1.95375 / 32.3 | element 15 |
| 28 | 15.847 | d28 | air |  |
| 29 | 101.148 | 3.41 | 1.53775 / 74.7 | element 16 |
| 30 | -9.045 | 0.6 | 1.755 / 52.3 | element 17 |
| 31 | 30.237 | 2.76 | air |  |
| 32 | 32.332 | 4.09 | 1.54814 / 45.8 | element 18 |
| 33 | -16.035 | 3.79 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 7.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1.53964 | -1.42098E-05 | -1.39049E-07 | -1.91171E-09 |
| 11 | 7.04768 | -8.74385E-05 | -2.03199E-07 | -1.83212E-09 |
| 17 | -0.696897 | 1.17324E-05 | 5.1131E-08 | 3.00329E-10 |
| 18 | -8966.88 | 5.22479E-05 | -8.08572E-08 | -5.23661E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.15 | mm | 0.0446 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.26 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 55.61 | mm | 0.222 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.26 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 217.27 | mm | 0.869 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.26 | mm | 0.109 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_1` (calculated 12.2101): printed BF 12.26 is the fixed air distance to the
  image plane (3.79+2/1.51633+7.15=12.259); the paraxial focus at this position is 12.21.
- **Doubtful value** `bf_2` (calculated 12.2092): same, paraxial focus 12.21 against the fixed
  printed BF 12.26.
