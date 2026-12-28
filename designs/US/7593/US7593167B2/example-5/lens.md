# Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.87 to 6

- lens: US7593167B2/example-5
- source: US7593167B2
- example: Example 5, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.2
- f_number: 2.87 to 6
- half_field_deg: 38.3 to 9.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus having three-unit zoom lens system". It has 6 elements and 5 aspheric surfaces. The focal
length is 5.8 to 22.2 mm at f/2.87 to 6, with a half field of 38.3 to 9.85 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.87 | 38.3 | 16.69 | 6.77 | 1.3 |
| 2 | 11.5 | 3.95 | 18.85 | 6.44 | 6.98 | 5.4 |
| 3 | 22.2 | 6 | 9.845 | 1.5 | 6.99 | 13.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -113.961 | 0.7 | 1.883 / 40.76 | element 1, asphere |
| 2 | 5.94 | 1.65 | air | asphere |
| 3 | 10.858 | 1.73 | 1.84666 / 23.78 | element 2 |
| 4 | 50.171 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.509 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 10.1 | 0.54 | 1.90366 / 31.32 | element 4 |
| 8 | 3.983 | 2.15 | 1.62263 / 58.16 | element 5 |
| 9 | -24.449 | d9 | air | asphere |
| 10 | -3.808 | 1 | 1.497 / 81.54 | element 6, asphere |
| 11 | -5.865 | d11 | air |  |
| 12 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.53177E-04 | 3.25017E-05 | -8.64611E-07 | 8.14308E-09 |
| 2 | 0 | -1.03578E-03 | 2.37354E-05 | -4.40077E-07 | -2.03801E-08 |
| 6 | -0.246 | -1.98445E-04 | -1.40006E-05 | 1.28259E-06 | 0 |
| 9 | 13.738 | 1.07699E-03 | 1.12355E-05 | 1.16855E-06 | 6.4667E-07 |
| 10 | -0.461 | -7.07395E-04 | -5.05995E-05 | -6.19626E-07 | -1.06047E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.03 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.3 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.13 | mm | 0.0285 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.3 | mm | 0.0612 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
