# Zoom lens, 22 elements, 22 to 220 mm, f/4 to 8

- lens: US10359604B2/data-3
- source: US10359604B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22 to 220
- f_number: 4 to 8
- half_field_deg: 35.25 to 4.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements and 2 aspheric surfaces. The focal length is 22 to 220 mm at
f/4 to 8, with a half field of 35.25 to 4.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d22 | d23 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22 | 4 | 35.25 | 1 | 41.2 | 23.35 | 30.29 | 12.41 |
| 2 | 70 | 4 | 12.52 | 28.91 | 13.29 | 20.57 | 15.46 | 30.02 |
| 3 | 220 | 8 | 4.04 | 40.47 | 1.74 | 0.54 | 2.07 | 63.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.688 | 3.2 | 1.7725 / 49.6 | element 1 |
| 2 | 47.058 | 15.77 | air |  |
| 3 | -86.194 | 2.7 | 1.7725 / 49.6 | element 2 |
| 4 | 217.037 | 0.35 | air |  |
| 5 | 104.418 | 5.74 | 1.80809 / 22.8 | element 3 |
| 6 | -293.318 | 1.17 | air |  |
| 7 | -2391.685 | 4.66 | 1.59522 / 67.7 | element 4 |
| 8 | -93.125 | 6.19 | air |  |
| 9 | 438.426 | 2.1 | 1.85478 / 24.8 | element 5 |
| 10 | 52.091 | 8.55 | 1.497 / 81.5 | element 6 |
| 11 | -154.858 | 0.15 | air |  |
| 12 | 100.291 | 3.66 | 1.497 / 81.5 | element 7 |
| 13 | -990.42 | 0.15 | air |  |
| 14 | 73.462 | 6.11 | 1.72916 / 54.7 | element 8 |
| 15 | -240.712 | d15 | air |  |
| 16 | -1719.627 | 1.4 | 1.883 / 40.8 | element 9, asphere |
| 17 | 29.503 | 3.72 | air |  |
| 18 | -554.336 | 1.2 | 1.59522 / 67.7 | element 10 |
| 19 | 28.294 | 4.14 | 1.85478 / 24.8 | element 11 |
| 20 | -331.884 | 2.87 | air |  |
| 21 | -39.703 | 1.2 | 1.76385 / 48.5 | element 12 |
| 22 | 395.083 | d22 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 47.874 | 3.33 | 1.59522 / 67.7 | element 13 |
| 25 | 106.84 | d25 | air | asphere |
| 26 | 124.439 | 4.98 | 1.497 / 81.5 | element 14 |
| 27 | -83.475 | 0.2 | air |  |
| 28 | 114.925 | 1.66 | 2.00069 / 25.5 | element 15 |
| 29 | 59.075 | 5.39 | 1.497 / 81.5 | element 16 |
| 30 | -102.606 | d30 | air |  |
| 31 | 903.823 | 1.3 | 2.001 / 29.1 | element 17 |
| 32 | 55.262 | 5.33 | air |  |
| 33 | 70.059 | 1.3 | 1.53172 / 48.8 | element 18 |
| 34 | 43.254 | 3.27 | 1.95906 / 17.5 | element 19 |
| 35 | 93.39 | 11.99 | air |  |
| 36 | 71.795 | 8.06 | 1.43875 / 94.9 | element 20 |
| 37 | -68.391 | 0.2 | air |  |
| 38 | 49.151 | 12.71 | 1.43875 / 94.9 | element 21 |
| 39 | -37.526 | 1.87 | 1.883 / 40.8 | element 22 |
| 40 | 107.169 | 50.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 1622.5 | 2.01285E-06 | -7.56067E-10 | -2.64653E-12 |
| 25 | 0 | 3.4721E-06 | 3.46178E-10 | -6.1101E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22 | mm | 0.088 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.74 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.74 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 220 | mm | 0.88 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.74 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
