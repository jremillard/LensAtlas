# Zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-2
- source: US11079577B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.06 to 17.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 15 elements and 4
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.06 to
17.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d17 | d20 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.06 | 64.992 | 7.938 | 2.5 | 8.103 | 2 | 12.267 | 16.687353 |
| 2 | 50 | 2.92 | 23.99 | 11.651 | 1 | 9.805 | 6.811 | 4.908 | 22.329 | 24.961705 |
| 3 | 67.9 | 2.92 | 17.81 | 2.111 | 1 | 17.785 | 2 | 2.763 | 34.572 | 25.254886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.9946 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 27.7434 | 15.922 | air | asphere |
| 3 | -285.3676 | 2.1 | 1.67798 / 54.89 | element 2, asphere |
| 4 | 50.5985 | 6.605 | 2.001 / 29.14 | element 3 |
| 5 | 262.085 | d5 | air |  |
| 6 | 93.3673 | 4.795 | 1.83481 / 42.73 | element 4 |
| 7 | -123.3006 | 1.5 | 1.80518 / 25.45 | element 5 |
| 8 | -254.1381 | d8 | air |  |
| 9 | 40.5927 | 1.5 | 1.79504 / 28.69 | element 6 |
| 10 | 25.0002 | 10.749 | 1.603 / 65.44 | element 7 |
| 11 | -105.9135 | d11 | air |  |
| 12 | infinity | 2.54 | air | stop |
| 13 | -52.6667 | 1.3 | 1.85026 / 32.35 | element 8 |
| 14 | 33.3539 | 4.586 | air |  |
| 15 | 37.2026 | 1.3 | 1.7495 / 35.25 | element 9 |
| 16 | 25.381 | 5.571 | 1.80809 / 22.74 | element 10 |
| 17 | -234.967 | d17 | air |  |
| 18 | 62.4943 | 1.3 | 1.80518 / 25.45 | element 11 |
| 19 | 18.1697 | 8.2 | 1.55332 / 71.68 | element 12 |
| 20 | -42.1612 | d20 | air | asphere |
| 21 | -6257.4714 | 3.6 | 1.80301 / 25.53 | element 13, asphere |
| 22 | -49.3227 | 1.875 | air |  |
| 23 | -33.3339 | 1.2 | 1.72825 / 28.38 | element 14 |
| 24 | 70.6726 | d24 | air |  |
| 25 | 47.6911 | 7.458 | 1.902 / 25.26 | element 15 |
| 26 | 110.0504 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 3.47464E-06 | 2.06289E-09 | -2.87066E-12 | 6.84678E-15 | -3.0513E-18 |
| 3 | 0 | -3.34275E-07 | -6.53686E-10 | 1.41918E-12 | -6.87012E-16 | 0 |
| 20 | 0 | 3.21231E-06 | -2.72101E-08 | 1.74184E-10 | -4.74606E-13 | 0 |
| 21 | 0 | 4.04674E-06 | -1.32981E-08 | 1.27233E-10 | -1.86784E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.69 | mm | 0.0668 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.06 deg, position 1 | 19.31 | mm | 0.386 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.96 | mm | 0.0998 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.26 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
