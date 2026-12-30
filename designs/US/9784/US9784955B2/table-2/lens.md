# Zoom lens, 13 elements, 3.95 to 31 mm, f/1.64 to 4.3

- lens: US9784955B2/table-2
- source: US9784955B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.95 to 31
- f_number: 1.64 to 4.3
- half_field_deg: 58.2 to 8.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 3.95 to 31 mm
at f/1.64 to 4.3, with a half field of 58.2 to 8.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.95 | 1.64 | 58.2 | 0.75 | 58.77 | 2.29 | 2.13 | 3.72613 |
| 2 | 20.03 | 3.14 | 12.5 | 38.48 | 7.93 | 16.19 | 1.35 | 3.71658 |
| 3 | 31 | 4.3 | 8.06 | 34.62 | 1.9 | 26.45 | 0.97 | 3.73091 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.29 | 2.1 | 1.80000 / 29.8 | element 1 |
| 2 | 43.979 | 7.8 | 1.80400 / 46.6 | element 2 |
| 3 | 90.581 | d3 | air |  |
| 4 | 43.771 | 1.1 | 2.00100 / 29.1 | element 3 |
| 5 | 13.355 | 8.28 | air |  |
| 6 | -2025.1 | 0.8 | 1.88300 / 40.8 | element 4 |
| 7 | 29.738 | 5.04 | air |  |
| 8 | -26.155 | 0.8 | 1.49700 / 81.5 | element 5 |
| 9 | 359.884 | 0.15 | air |  |
| 10 | 50.367 | 4 | 1.95906 / 17.5 | element 6 |
| 11 | -140.422 | d11 | air |  |
| 12 | infinity | 0.15 | air | stop |
| 13 | 13.834 | 3.92 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -35.672 | 0.15 | air | asphere |
| 15 | 13.089 | 0.95 | 1.73800 / 32.3 | element 8 |
| 16 | 8.331 | 0.36 | air |  |
| 17 | 8.414 | 2.76 | 1.91082 / 35.3 | element 9 |
| 18 | 11.769 | 1.55 | air |  |
| 19 | 27.387 | 0.45 | 2.00100 / 29.1 | element 10 |
| 20 | 7.109 | 3.19 | 1.49700 / 81.5 | element 11 |
| 21 | -31.899 | d21 | air |  |
| 22 | -25.535 | 0.75 | 1.53996 / 59.5 | element 12 |
| 23 | 10.393 | 2.92 | air |  |
| 24 | 14.732 | 3.9 | 1.49710 / 81.6 | element 13, asphere |
| 25 | -9.657 | d25 | air | asphere |
| 26 | infinity | 1.2 | 1.51633 / 64.1 | prism, filter or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.85339E-05 | -1.11459E-07 | 7.62958E-10 | -5.61082E-12 |
| 14 | 0 | 4.63725E-05 | -1.42645E-07 | 1.52542E-09 | -7.17975E-12 |
| 24 | 0 | -1.23278E-04 | -7.70389E-07 | 2.13878E-08 | 0 |
| 25 | 0 | 2.46643E-04 | -2.73811E-06 | 4.14464E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20.03 | mm | 0.0801 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5 deg, position 2 | 4.6 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.06 deg, position 3 | 4.6 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
