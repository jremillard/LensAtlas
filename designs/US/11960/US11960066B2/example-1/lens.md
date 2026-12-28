# Zoom lens, 17 elements, 16.5 to 53.81 mm, f/2.9

- lens: US11960066B2/example-1
- source: US11960066B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 53.81
- f_number: 2.9
- half_field_deg: 42.26 to 13.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 4 aspheric surfaces. The focal length is 16.5 to 53.81 mm at f/2.9, with a half
field of 42.26 to 13.98 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 2.9 | 42.26 | 1 | 14.42 | 1.73 | 3.14 | 14.18 |
| 2 | 27.55 | 2.9 | 25.94 | 10.82 | 5.47 | 2.88 | 9.24 | 12.29 |
| 3 | 53.81 | 2.9 | 13.98 | 26.55 | 1.17 | 2.06 | 21.03 | 10.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.907 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 65.733 | 6.4 | 1.61997 / 63.9 | element 2 |
| 3 | 375.431 | 0.15 | air |  |
| 4 | 49.725 | 6.89 | 1.755 / 52.3 | element 3 |
| 5 | 195.174 | d5 | air |  |
| 6 | 59.541 | 1.5 | 1.91082 / 35.3 | element 4 |
| 7 | 13.279 | 7.12 | air |  |
| 8 | -34.401 | 1 | 1.61997 / 63.9 | element 5 |
| 9 | 16.635 | 4.95 | 2.00069 / 25.5 | element 6 |
| 10 | 3167.419 | 2.05 | air |  |
| 11 | -18.97 | 1 | 1.816 / 46.6 | element 7 |
| 12 | -27.118 | d12 | air |  |
| 13 | 63.703 | 2.89 | 1.68948 / 31 | element 8, asphere |
| 14 | -99.524 | 1.99 | air | asphere |
| 15 | infinity | 1.6 | air | stop |
| 16 | 34.995 | 1 | 1.92286 / 18.9 | element 9 |
| 17 | 22.173 | 5.92 | 1.497 / 81.5 | element 10 |
| 18 | -27.379 | 0.5 | air |  |
| 19 | 29.006 | 3.98 | 1.497 / 81.5 | element 11 |
| 20 | -51.3 | 0.8 | 1.79952 / 42.2 | element 12 |
| 21 | 17.375 | 1.25 | air |  |
| 22 | 15.325 | 6.22 | 1.61881 / 63.9 | element 13, asphere |
| 23 | -19.673 | d23 | air | asphere |
| 24 | -2180.198 | 0.8 | 1.618 / 63.4 | element 14 |
| 25 | 13.874 | 1.79 | air |  |
| 26 | 110.502 | 0.81 | 1.53172 / 48.8 | element 15 |
| 27 | 12.881 | 3.31 | 1.6968 / 55.5 | element 16 |
| 28 | 35.478 | d28 | air |  |
| 29 | -63.517 | 3.37 | 1.91082 / 35.3 | element 17 |
| 30 | -29.61 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 13 | 0 | -5.42417E-05 | -3.1693E-07 | 6.13967E-09 | -6.00779E-11 | 2.86581E-13 | 0 |
| 14 | 0 | -3.8056E-05 | -4.63751E-08 | 1.22944E-09 | 0 | 0 | 0 |
| 22 | 0 | -5.29719E-05 | -2.59814E-07 | 1.05461E-08 | -2.66191E-10 | 3.17312E-12 | -1.46144E-14 |
| 23 | 0 | 3.28246E-05 | -3.67629E-07 | 1.07289E-08 | -2.30132E-10 | 2.56287E-12 | -1.12454E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.18 | mm | 0.0567 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.26 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 27.55 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.29 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.81 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.01 | mm | 0.04 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
