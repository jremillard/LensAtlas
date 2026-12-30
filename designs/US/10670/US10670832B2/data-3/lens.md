# Zoom lens, 17 elements, 24.6 to 102 mm, f/4.12

- lens: US10670832B2/data-3
- source: US10670832B2
- example: Numerical Data 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.6 to 102
- f_number: 4.12
- half_field_deg: 41.33 to 11.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 7 aspheric surfaces. The focal length is 24.6 to 102 mm
at f/4.12, with a half field of 41.33 to 11.98 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d26 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.6 | 4.12 | 41.33 | 2.44 | 19.03 | 0.8 | 13.11 | 1 | 13.637295 |
| 2 | 50 | 4.12 | 23.4 | 9.3 | 5.67 | 7.57 | 6.34 | 1 | 31.346675 |
| 3 | 102 | 4.12 | 11.98 | 41.41 | 2 | 9.2 | 4.71 | 12.58 | 30.090771 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.283 | 2.4 | 1.85478 / 24.8 | element 1 |
| 2 | 87.083 | 6.17 | 1.497 / 81.5 | element 2 |
| 3 | 550.059 | 0.15 | air | |
| 4 | 50.802 | 6.98 | 1.59522 / 67.7 | element 3 |
| 5 | 146.905 | d5 | air | |
| 6 | infinity | 1.3 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 15.549 | 6.71 | air | asphere |
| 8 | -52.935 | 1 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 237.079 | 2.65 | 1.84666 / 23.8 | element 6 |
| 10 | -42.98 | 1.61 | air | |
| 11 | -17.616 | 1 | 1.59522 / 67.7 | element 7 |
| 12 | -134.606 | 0.15 | air | |
| 13 | 72.524 | 1.92 | 1.90366 / 31.3 | element 8 |
| 14 | -1276.143 | d14 | air | |
| 15 | infinity | 0.3 | air | stop |
| 16 | 18.428 | 7.79 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -73.149 | 2.42 | air | asphere |
| 18 | 24.754 | 1.2 | 1.90366 / 31.3 | element 10 |
| 19 | 11.941 | 7.84 | 1.497 / 81.5 | element 11 |
| 20 | -51.31 | 0.15 | air | |
| 21 | 126.267 | 4.45 | 1.497 / 81.5 | element 12 |
| 22 | -17.021 | 1 | 1.61772 / 49.8 | element 13 |
| 23 | -211.188 | d23 | air | |
| 24 | 144.617 | 3 | 1.84666 / 23.8 | element 14 |
| 25 | -23.508 | 0.9 | 1.91082 / 35.3 | element 15 |
| 26 | 33.323 | d26 | air | |
| 27 | -80.32 | 1.4 | 1.854 / 40.4 | element 16, asphere |
| 28 | infinity | d28 | air | asphere |
| 29 | 72.323 | 5.97 | 1.58267 / 46.4 | element 17 |
| 30 | -66.523 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.93701E-05 | 2.31122E-08 | -1.67313E-10 | 4.40103E-13 |
| 7 | 0 | -8.36603E-06 | 1.58424E-07 | -1.01097E-09 | 7.41530E-12 |
| 8 | 0 | -9.92583E-06 | 1.32318E-08 | -2.07092E-10 | 0 |
| 16 | 0 | -1.53495E-05 | -2.84937E-08 | 3.60916E-11 | -4.00620E-13 |
| 17 | 0 | 1.35491E-05 | -1.60301E-08 | 2.06878E-11 | 0 |
| 27 | 0 | -1.59541E-04 | 7.20505E-07 | -1.74745E-09 | 8.78750E-14 |
| 28 | 0 | -1.36842E-04 | 7.55431E-07 | -2.16732E-09 | 2.27327E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6 | mm | 0.0984 | printed | lens table of Numerical Data 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.64 | mm | 0.0546 | printed | lens table of Numerical Data 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Numerical Data 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.35 | mm | 0.125 | printed | lens table of Numerical Data 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Numerical Data 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.1 | mm | 0.12 | printed | lens table of Numerical Data 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
