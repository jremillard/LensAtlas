# Zoom lens, 13 elements, 14.24 to 97.85 mm, f/3.92 to 6.42

- lens: US9557542B2/example-1
- source: US9557542B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.24 to 97.85
- f_number: 3.92 to 6.42
- half_field_deg: 42.85 to 6.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 9 aspheric surfaces. The focal length is 14.24 to 97.85 mm at f/3.92
to 6.42, with a half field of 42.85 to 6.32 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 14.24 | 3.92 | 42.853 | 0.5 | 24.72 | 3.6 | 15.29 |
| 2 | 23.01 | 4.71 | 26.233 | 3.09 | 14.59 | 4.3 | 20.12 |
| 3 | 37.51 | 5.19 | 16.1585 | 9.54 | 7.47 | 5.77 | 21.21 |
| 4 | 60.46 | 5.16 | 10.075 | 18.02 | 3.61 | 5.37 | 21.6 |
| 5 | 97.85 | 6.42 | 6.322 | 21.8 | 1.5 | 2.4 | 34.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.032 | 1.1 | 2.00069 / 25.46 | element 1 |
| 2 | 41.649 | 0.11 | air |  |
| 3 | 41.52 | 4.81 | 1.497 / 81.61 | element 2 |
| 4 | -351.575 | 0.1 | air |  |
| 5 | 27.472 | 3.78 | 1.72916 / 54.68 | element 3 |
| 6 | 80 | d6 | air |  |
| 7 | 155.813 | 0.9 | 1.91082 / 35.25 | element 4 |
| 8 | 10.39 | 5.05 | air |  |
| 9 | 330.772 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 26.166 | 0.62 | air | asphere |
| 11 | 42.148 | 2.4 | 1.95906 / 17.47 | element 6 |
| 12 | -47.963 | 0.33 | air |  |
| 13 | -45.405 | 0.8 | 1.85135 / 40.1 | element 7 |
| 14 | -176.808 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 8.128 | 3.32 | 1.58313 / 59.38 | element 8, asphere |
| 17 | -53.435 | 0.22 | air | asphere |
| 18 | 26.421 | 1.44 | 1.497 / 81.61 | element 9 |
| 19 | -45.343 | 0.8 | 1.883 / 40.76 | element 10 |
| 20 | 7.739 | 1.12 | air |  |
| 21 | 10.233 | 3.65 | 1.497 / 81.61 | element 11, asphere |
| 22 | -12.827 | d22 | air | asphere |
| 23 | -262.263 | 0.8 | 1.741 / 52.64 | element 12 |
| 24 | 11.953 | 1.23 | air |  |
| 25 | 11.852 | 1.46 | 1.52542 / 55.78 | element 13, asphere |
| 26 | 19.596 | d26 | air | asphere |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.12993E-04 | 2.62518E-06 | -2.13001E-08 | 5.04146E-11 |
| 10 | 0 | -2.93713E-04 | 3.069E-06 | -2.67107E-08 | 1.05948E-10 |
| 14 | 0 | -5.27708E-05 | 8.61739E-08 | 0 | 0 |
| 16 | -0.635 | 6.37055E-05 | 5.99251E-07 | 8.04546E-09 | 0 |
| 17 | 0 | 1.39205E-04 | -9.24474E-07 | 0 | 0 |
| 21 | 0 | -5.47595E-05 | -4.65279E-07 | 6.94184E-09 | 0 |
| 22 | 0 | 8.98292E-05 | 2.5441E-07 | 2.15866E-08 | 0 |
| 25 | 0 | -1.98813E-05 | -1.62526E-07 | -4.76192E-09 | 0 |
| 26 | 0 | -3.44458E-05 | 1.54369E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.24 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.853 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.01 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 37.51 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 60.46 | mm | 0.242 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 97.85 | mm | 0.391 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
