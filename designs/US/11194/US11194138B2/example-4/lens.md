# Zoom lens, 20 elements, 10.77 to 20.39 mm, f/2.53 to 2.83

- lens: US11194138B2/example-4
- source: US11194138B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.77 to 20.39
- f_number: 2.53 to 2.83
- half_field_deg: 87.64 to 42.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 20 elements and 2 aspheric surfaces. The focal length is 10.77 to 20.39 mm at
f/2.53 to 2.83, with a half field of 87.64 to 42.56 degrees. The table gives 2 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d23 | d29 |
|---|---|---|---|---|---|---|
| 1 | 10.77 | 2.53 | 87.64 | 67.36 | 12.1 | 3 |
| 2 | 20.39 | 2.83 | 42.56 | 4.76 | 12.32 | 27.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.007 | 3.5 | 1.91082 / 35.3 | element 1 |
| 2 | 32.263 | 26.06 | air |  |
| 3 | -373.012 | 2.1 | 1.8515 / 40.8 | element 2 |
| 4 | 94.277 | 8.61 | air |  |
| 5 | -107.334 | 2 | 1.59522 / 67.7 | element 3 |
| 6 | 64.854 | 14.45 | 1.883 / 40.8 | element 4 |
| 7 | -78.886 | 5.71 | air |  |
| 8 | -45.365 | 2.2 | 1.59522 / 67.7 | element 5 |
| 9 | 116.053 | 3.48 | air |  |
| 10 | 1432.742 | 11.45 | 1.7725 / 49.6 | element 6, asphere |
| 11 | -51.451 | 3.88 | air |  |
| 12 | -53.08 | 1.8 | 1.59522 / 67.7 | element 7 |
| 13 | 97.078 | 5.25 | 1.804 / 46.6 | element 8 |
| 14 | -2237.484 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 145.083 | 6.25 | 1.90366 / 31.3 | element 9 |
| 17 | -38.62 | 1.4 | 1.8081 / 22.8 | element 10 |
| 18 | 363.948 | 11.12 | air |  |
| 19 | -69.112 | 1.75 | 1.804 / 46.6 | element 11 |
| 20 | 30.912 | 6.35 | 1.72825 / 28.5 | element 12 |
| 21 | -163.245 | 1.6 | air |  |
| 22 | 35.621 | 7.7 | 1.497 / 81.5 | element 13 |
| 23 | -100.029 | d23 | air | asphere |
| 24 | -66.247 | 1.4 | 1.83481 / 42.7 | element 14 |
| 25 | 89.24 | 10.45 | 1.43875 / 94.7 | element 15 |
| 26 | -36.902 | 0.8 | air |  |
| 27 | 60.716 | 13.6 | 1.43875 / 94.7 | element 16 |
| 28 | -27.559 | 1.8 | 1.883 / 40.8 | element 17 |
| 29 | -51.454 | d29 | air |  |
| 30 | -106.874 | 1.9 | 1.7725 / 49.6 | element 18 |
| 31 | 106.874 | 7.6 | 1.43875 / 94.7 | element 19 |
| 32 | -60.437 | 1 | air |  |
| 33 | 80.316 | 4.15 | 1.59349 / 67 | element 20 |
| 34 | 552.233 | 42.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 7.56914E-07 | 1.91191E-10 | -1.36602E-14 | 3.98716E-17 | -1.39781E-19 |
| 23 | 0 | 3.50876E-06 | -6.28868E-10 | -2.40355E-12 | 3.48706E-15 | -9.82999E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.77 | mm | 0.0431 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.04 | mm | 0.168 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 87.64 deg, position 1 | 14.82 | mm | 0.296 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.39 | mm | 0.0816 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.04 | mm | 0.168 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.56 deg, position 2 | 14.82 | mm | 0.296 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
