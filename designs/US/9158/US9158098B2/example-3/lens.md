# Zoom lens, 11 elements, 4.55 to 174.87 mm, f/3.88 to 6.88

- lens: US9158098B2/example-3
- source: US9158098B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 174.87
- f_number: 3.88 to 6.88
- half_field_deg: 42.5 to 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 11 elements and 6 aspheric surfaces. The focal length is 4.55 to
174.87 mm at f/3.88 to 6.88, with a half field of 42.5 to 1.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.88 | 42.5 | 0.48 | 17.31 | 1.47 | 2.42 | 8.34 |
| 2 | 28.21 | 5 | 8.05 | 19.34 | 7.16 | 9.32 | 9 | 4.49 |
| 3 | 174.87 | 6.88 | 1.4 | 28.61 | 0.5 | 5.42 | 30.1 | 1.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.672 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 24.799 | 0.13 | air |  |
| 3 | 24.64 | 4.65 | 1.497 / 81.54 | element 2 |
| 4 | -251.69 | 0.15 | air |  |
| 5 | 24.626 | 3.6 | 1.497 / 81.54 | element 3 |
| 6 | 169.568 | d6 | air |  |
| 7 | -133.765 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 6.757 | 2.27 | air |  |
| 9 | -8.308 | 0.45 | 1.74156 / 49.21 | element 5, asphere |
| 10 | 25.509 | 0.48 | air | asphere |
| 11 | 19.169 | 1.48 | 1.94595 / 17.98 | element 6 |
| 12 | -40.121 | d12 | air |  |
| 13 | infinity | 0.66 | air | stop |
| 14 | 6.549 | 2.76 | 1.58313 / 59.46 | element 7, asphere |
| 15 | -38.493 | 0.58 | air | asphere |
| 16 | 23.27 | 1.05 | 1.91082 / 35.25 | element 8 |
| 17 | 4.859 | 2.68 | 1.48749 / 70.23 | element 9 |
| 18 | -14.732 | d18 | air |  |
| 19 | 36.768 | 0.62 | 1.51633 / 64.14 | element 10 |
| 20 | 10.07 | d20 | air |  |
| 21 | -35.811 | 2.2 | 1.4971 / 81.56 | element 11, asphere |
| 22 | -8.092 | d22 | air | asphere |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 6.34015E-04 | 2.18875E-05 | -3.31401E-06 | 1.17218E-07 |
| 10 | 0 | 5.72573E-04 | 6.94117E-07 | -2.13581E-06 | 8.95311E-08 |
| 14 | 0 | -3.39715E-04 | 5.64902E-06 | -4.89183E-07 | 2.47289E-09 |
| 15 | 0 | 1.97393E-04 | 9.3721E-06 | -7.55161E-07 | 1.29566E-08 |
| 21 | 0 | -6.8352E-04 | -3.97071E-06 | 1.65522E-06 | -7.97399E-08 |
| 22 | 0 | -2.86777E-04 | 4.09813E-06 | 8.99804E-07 | -4.54312E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28.21 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 174.87 | mm | 0.699 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
