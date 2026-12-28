# Zoom lens, 8 elements, 4.97 to 23.29 mm, f/2.86 to 6.02

- lens: US8154648B2/example-4
- source: US8154648B2
- example: Example 4, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.97 to 23.29
- f_number: 2.86 to 6.02
- half_field_deg: 41.9 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.97 to 23.29 mm at
f/2.86 to 6.02, with a half field of 41.9 to 9 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.97 | 2.86 | 41.895 | 15.64 | 2.87 | 2.84 |
| 2 | 11.14 | 4.66 | 18.77 | 5.2 | 9.7 | 1.97 |
| 3 | 23.29 | 6.02 | 9 | 0.2 | 21.04 | 2.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.77 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.223 | 1.69 | air | asphere |
| 3 | 11.193 | 1.67 | 2.00178 / 19.3 | element 2 |
| 4 | 25.783 | d4 | air |  |
| 5 | 5.028 | 1.88 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 26.919 | 0.1 | air | asphere |
| 7 | 8.396 | 1.48 | 1.883 / 40.76 | element 4 |
| 8 | 32.017 | 0.6 | 1.84666 / 23.78 | element 5 |
| 9 | 4.168 | 0.6 | air |  |
| 10 | 9.935 | 1.09 | 1.65412 / 39.68 | element 6 |
| 11 | -61.878 | 0.3 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -15.998 | 1.9 | 1.55332 / 71.68 | element 7, asphere |
| 14 | -6.455 | d14 | air | asphere |
| 15 | -7.654 | 0.85 | 1.5254 / 56.25 | element 8, asphere |
| 16 | -15.418 | 0.3 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.79963E-04 | -1.48583E-05 | 2.04528E-07 | -1.26564E-09 |
| 2 | 0 | 3.39406E-04 | -1.07046E-05 | -1.11476E-07 | 1.68906E-10 |
| 5 | 0 | -1.26615E-04 | -1.07869E-05 | 6.1318E-06 | 0 |
| 6 | 0 | 8.19692E-04 | 4.53322E-06 | 1.0533E-05 | 3.1952E-08 |
| 13 | 0 | -2.57078E-04 | -1.48954E-04 | 1.07509E-05 | -8.21444E-08 |
| 14 | 0 | 9.62948E-04 | -1.55832E-04 | 6.49494E-06 | 8.75571E-08 |
| 15 | 0 | 2.48017E-03 | -3.09823E-04 | 1.14834E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.97 | mm | 0.0199 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.895 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.14 | mm | 0.0446 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.29 | mm | 0.0932 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 1.61663): one fb (1.70) printed for all positions; the table
  gives 1.617.
