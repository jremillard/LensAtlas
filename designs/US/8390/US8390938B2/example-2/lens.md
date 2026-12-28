# Zoom lens, 7 elements, 4.53 to 21.74 mm, f/3.5 to 6

- lens: US8390938B2/example-2
- source: US8390938B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 21.74
- f_number: 3.5 to 6
- half_field_deg: 49.03 to 9.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.53 to 21.74 mm at f/3.5
to 6, with a half field of 49.03 to 9.96 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.53 | 3.5 | 49.03 | 16.55 | 2 | 3.11 |
| 2 | 9.8 | 5.11 | 21.69 | 6.1 | 7.26 | 3.42 |
| 3 | 21.74 | 6 | 9.955 | 1.5 | 20.18 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.34 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.777 | 1.52 | air | asphere |
| 3 | 10.86 | 2 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 30.132 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.337 | 2 | 1.69839 / 56.54 | element 3, asphere |
| 7 | -16.575 | 0.1 | air | asphere |
| 8 | 12.761 | 1.75 | 1.83481 / 42.71 | element 4 |
| 9 | -9.077 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 3.726 | 0.6 | air |  |
| 11 | 6.026 | 1.1 | 1.497 / 81.54 | element 6 |
| 12 | 10.694 | d12 | air |  |
| 13 | 604.034 | 1.6 | 1.85135 / 40.1 | element 7 |
| 14 | -15.867 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.6888E-04 | -8.84965E-06 | 6.14251E-08 | 0 |
| 2 | -3.135 | 1.34192E-03 | 1.05982E-06 | -5.74933E-07 | 8.39406E-09 |
| 3 | 0 | -1.1954E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.19553E-04 | -1.03634E-06 | -2.38329E-08 | 0 |
| 6 | -0.438 | -3.79081E-04 | 3.77178E-05 | -6.63306E-06 | 7.546E-07 |
| 7 | 0 | 5.13385E-04 | 2.51731E-05 | -5.09002E-06 | 8.5342E-07 |
| 14 | 0 | 1.92331E-04 | -4.48192E-06 | 4.05357E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.03 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.27 | mm | 0.0171 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.32527): printed BF 4.27 is the sum of the printed spaces
  (plates t/n); paraxial focus at tele is 4.325.
