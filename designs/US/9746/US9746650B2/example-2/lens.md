# Camera lens, 18 elements, 17.5 mm, f/2.88

- lens: US9746650B2/example-2
- source: US9746650B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.5
- f_number: 2.88
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 6 aspheric surfaces. The focal length is 17.5 mm at f/2.88, with a half field of 41.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.77155 | 1.81 | 1.92286 / 18.9 | element 1 |
| 2 | 53.10639 | 5.5 | 1.755 / 52.32 | element 2 |
| 3 | 110.48687 | 0.1 | air |  |
| 4 | 49.47665 | 6.5 | 1.755 / 52.32 | element 3 |
| 5 | 166.22242 | 0.8 | air |  |
| 6 | 182.33261 | 2 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 13.3443 | 8.25 | air | asphere |
| 8 | -50.15599 | 1.01 | 1.755 / 52.32 | element 5 |
| 9 | 20.7198 | 4.429 | 1.92286 / 18.9 | element 6 |
| 10 | 148.70042 | 0.1 | air |  |
| 11 | 45.09775 | 5.061 | 1.741 / 52.64 | element 7 |
| 12 | -682.75037 | 2.5 | air |  |
| 13 | -23.22731 | 1 | 1.83481 / 42.72 | element 8 |
| 14 | -37.28721 | 16.915 | air |  |
| 15 | 27.63063 | 6 | 1.68893 / 31.16 | element 9, asphere |
| 16 | -53.66847 | 2 | air | asphere |
| 17 | infinity | 3.6 | air | stop |
| 18 | 161.71665 | 1.01 | 1.92286 / 18.9 | element 10 |
| 19 | 20.47699 | 5.962 | 1.497 / 81.54 | element 11 |
| 20 | -23.8736 | 1 | air |  |
| 21 | -34.00409 | 3.51 | 1.8061 / 33.27 | element 12 |
| 22 | -16.25557 | 0.8 | 1.6134 / 44.27 | element 13 |
| 23 | 39.33211 | 3.11 | air |  |
| 24 | 20.90754 | 5.36 | 1.59271 / 66.97 | element 14, asphere |
| 25 | -33.47861 | 2 | air | asphere |
| 26 | 47.26119 | 0.8 | 1.6516 / 58.55 | element 15 |
| 27 | 18.85026 | 3.5 | air |  |
| 28 | -48.5475 | 0.81 | 1.8 / 29.84 | element 16 |
| 29 | 143.34524 | 2.2 | 1.497 / 81.54 | element 17 |
| 30 | -71.64293 | 3.083 | air |  |
| 31 | 174.02299 | 4 | 1.95906 / 17.47 | element 18 |
| 32 | -78.09992 | 18.152 | air |  |
| 33 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 0.519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.9620653E-05 | 3.1383293E-06 | -1.0219252E-07 | -6.8961155E-09 | 2.2948859E-10 | 1.4121463E-11 | 3.5275757E-13 |
| 7 | -1.12914394 | -9.6545431E-06 | 2.0065424E-05 | -4.5289255E-06 | 5.5236802E-07 | -1.7493159E-08 | -2.1891943E-09 | 8.8333348E-11 |
| 15 | 0 | 5.4986393E-06 | -6.4084522E-06 | 1.166443E-06 | -6.886262E-08 | -1.6194088E-09 | 3.0402613E-10 | -1.0010587E-11 |
| 16 | 0 | 2.5821628E-05 | -4.5939788E-06 | 8.0766362E-07 | -2.4623593E-08 | -4.863439E-09 | 3.2260967E-10 | 1.7828829E-11 |
| 24 | 0 | -2.3576847E-05 | -1.7131604E-07 | -1.6285813E-07 | 3.6801875E-08 | -7.8661933E-10 | -3.4203485E-10 | 8.9192949E-14 |
| 25 | 0 | 2.1859445E-05 | -5.8470454E-06 | 8.9178132E-07 | -1.7829465E-08 | -5.2497097E-09 | -1.5296509E-10 | 3.816222E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -1.5356971E-14 | -2.4312443E-15 | -8.5106875E-17 | 3.9703906E-18 | 5.6263898E-19 | -1.9930005E-20 |
| 7 | 1.1349856E-11 | 9.4448552E-14 | -7.6839418E-14 | -2.6433171E-15 | 5.6967697E-16 | -1.6468255E-17 |
| 15 | 1.752449E-12 | -1.030085E-13 | 0 | 0 | 0 | 0 |
| 16 | -7.83858E-13 | -2.9050457E-14 | 0 | 0 | 0 | 0 |
| 24 | 3.328505E-12 | 1.3292463E-13 | -5.1657412E-15 | -3.2096116E-15 | -5.1830079E-17 | 2.0460142E-17 |
| 25 | 2.4547345E-12 | 6.0048694E-14 | 4.9353444E-15 | -3.1199947E-15 | -4.2902031E-16 | 4.5865461E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- A13-A16 are printed with only two values per block of three surfaces; they are assigned to
  surfaces 6, 7 and 24, 25, which a ray trace confirms.
