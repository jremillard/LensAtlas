# Zoom lens, 6 elements, 3.754 to 10.699 mm, f/3.2 to 5.2

- lens: US8331033B2/embodiment-4
- source: US8331033B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.754 to 10.699
- f_number: 3.2 to 5.2
- half_field_deg: 41.24 to 14.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and image pickup apparatus
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 3.754 to
10.699 mm at f/3.2 to 5.2, with a half field of 41.24 to 14.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.754 | 3.2 | 41.23755 | 2.66967 | 4.3591 | 1.37792 |
| 2 | 6.0206 | 4.416 | 25.53605 | 0.7 | 4.10576 | 3.60092 |
| 3 | 10.6988 | 5.2 | 14.73425 | 0.78255 | 0.87677 | 6.74737 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.6101 | 0.55 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.5728 | d2 | air | asphere |
| 3 | 4.9091 | 0.7619 | 1.6298 / 19.2 | element 2, asphere |
| 4 | 10.0889 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.1873 | 1.1902 | 1.53071 / 55.67 | element 3, asphere |
| 7 | -3.7832 | 0.2 | air | asphere |
| 8 | -11.1657 | 0.5 | 1.63493 / 23.89 | element 4, asphere |
| 9 | 2.6071 | 0.2 | air | asphere |
| 10 | 2.1724 | 0.8988 | 1.53071 / 55.67 | element 5, asphere |
| 11 | 1.9094 | d11 | air | asphere |
| 12 | 26.1549 | 1.6156 | 1.6298 / 19.2 | element 6, asphere |
| 13 | -10.6782 | 0.8768 | air | asphere |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5 | 3.4975E-05 | -2.3811E-05 | 8.2658E-07 |
| 2 | -2.6439 | 2.7465E-03 | -9.1294E-05 | 9.0311E-07 |
| 3 | -5 | 3.4545E-03 | -8.4642E-04 | 1.4317E-04 |
| 4 | -3.4334 | -8.7302E-04 | -5.1292E-04 | 1.6361E-04 |
| 6 | -0.9847 | 7.0798E-03 | 1.1301E-03 | 5.578E-04 |
| 7 | -3.3601 | 3.3391E-02 | -6.8196E-03 | 3.6382E-04 |
| 8 | -5 | 5.5362E-02 | -1.3383E-02 | -1.7622E-03 |
| 9 | -1.5074 | 5.5295E-02 | 1.2251E-02 | -4.2562E-03 |
| 10 | -1.2769 | -4.2206E-03 | 9.8202E-03 | -1.2616E-03 |
| 11 | -2.5874 | 1.7247E-02 | -6.5249E-03 | 1.7292E-03 |
| 12 | -4.9984 | -3.3826E-03 | 8.6972E-04 | -2.0514E-05 |
| 13 | 4.6501 | -2.9346E-03 | 5.7926E-04 | 2.9937E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.754 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.23755 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.5406 | mm | 0.00616 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 6.0206 | mm | 0.0241 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.53605 deg, position 2 | 2.9 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.5406 | mm | 0.00616 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 10.6988 | mm | 0.0428 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.73425 deg, position 3 | 2.9 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.5406 | mm | 0.00616 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens with wide-angle, middle and telephoto positions, focused at infinity. The printed BF is
  the sum of the printed distances to the design image plane (plate as t/n), which differs from the
  paraxial focus by up to 0.14 mm.
- **Doubtful value** `bf_1` (calculated 1.56961): the patent means something else, or the number is
  misprinted.
- **Doubtful value** `bf_2` (calculated 1.48949): printed BF 1.5406 is the sum of the printed
  distances to the design image plane; the paraxial focus is 1.4895.
- **Doubtful value** `bf_3` (calculated 1.43585): printed BF 1.5406 is the sum of the printed
  distances to the design image plane; the paraxial focus is 1.4359.
