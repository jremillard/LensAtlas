# Zoom lens, 10 elements, 6.05 to 23.45 mm, f/1.85 to 3.65

- lens: US8643764B2/table-13
- source: US8643764B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 23.45
- f_number: 1.85 to 3.65
- half_field_deg: 39.41 to 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 10 elements and 5 aspheric surfaces. The focal length is 6.05 to 23.45 mm at f/1.85 to 3.65,
with a half field of 39.41 to 11.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.85 | 39.405 | 30.78 | 4.5 | 3.95 | 2.65 |
| 2 | 11.88 | 2.32 | 21.475 | 9.72 | 10.25 | 5.6 | 2.65 |
| 3 | 23.45 | 3.65 | 11.015 | 2 | 28.52 | 3.53 | 2.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.308 | 1.3 | 1.58313 / 59.38 | element 1 |
| 2 | 12.456 | 4.68 | air | asphere |
| 3 | -73.175 | 1.2 | 1.816 / 46.62 | element 2 |
| 4 | 12.817 | 2.87 | air |  |
| 5 | 19.872 | 2.63 | 2.00069 / 25.46 | element 3 |
| 6 | 70.108 | d6 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 15.669 | 1.99 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 336.46 | 0.1 | air | asphere |
| 10 | 8.306 | 2.54 | 1.734 / 51.47 | element 5 |
| 11 | 16.309 | 0.8 | 1.76182 / 26.52 | element 6 |
| 12 | 6.314 | 2.02 | air |  |
| 13 | -100 | 0.7 | 1.69895 / 30.13 | element 7 |
| 14 | 19.39 | 2.5 | 1.51633 / 64.14 | element 8 |
| 15 | -14.108 | 0.32 | air | asphere |
| 16 | infinity | 0.1 | 1.59 / 30 |  |
| 17 | infinity | d17 | air |  |
| 18 | 18.851 | 2.7 | 1.48749 / 70.23 | element 9 |
| 19 | -36.406 | d19 | air |  |
| 20 | -38.875 | 1 | 1.58313 / 59.38 | element 10, asphere |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.898 | 4.94412E-05 | 5.12783E-08 | -3.52831E-09 | -2.6388E-12 |
| 8 | -0.869 | 1.24216E-05 | 1.18371E-06 | 0 | 0 |
| 9 | 0 | 4.55665E-05 | 1.32355E-06 | 0 | 0 |
| 15 | 0 | 2.41865E-05 | -8.36542E-07 | 0 | 0 |
| 20 | 0 | -1.81199E-04 | 2.47633E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11.88 | mm | 0.0475 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 23.45 | mm | 0.0938 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
