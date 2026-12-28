# Zoom lens, 10 elements, 5.08 to 17.7 mm, f/3.57 to 5.09

- lens: US7599125B2/example-4
- source: US7599125B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 17.7
- f_number: 3.57 to 5.09
- half_field_deg: 41.13 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having wide angle zoom
lens system". It has 10 elements and 7 aspheric surfaces. The focal length is 5.08 to 17.7 mm at
f/3.57 to 5.09, with a half field of 41.13 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.57 | 41.135 | 0.6 | 9.05 | 7.75 | 2.76 | 2.85 |
| 2 | 9.37 | 3.98 | 21.29 | 5.62 | 4.05 | 5.16 | 5.36 | 2.83 |
| 3 | 17.7 | 5.09 | 11.8 | 9.06 | 0.6 | 1 | 9.28 | 3.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14705.084 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.212 | 2.21 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 27.929 | 2.69 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -12.555 | d6 | air | asphere |
| 7 | -14.917 | 0.7 | 1.8061 / 40.92 | element 3, asphere |
| 8 | 218.645 | 0.4 | air | asphere |
| 9 | -35.642 | 1.91 | 1.92286 / 20.88 | element 4 |
| 10 | -9.232 | 0.6 | 1.883 / 40.76 | element 5 |
| 11 | 433.819 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.465 | 2.28 | 1.497 / 81.54 | element 6, asphere |
| 14 | -28.835 | 0.2 | air | asphere |
| 15 | 23.174 | 3.27 | 1.497 / 81.54 | element 7 |
| 16 | -13.702 | 0.25 | air |  |
| 17 | 7.052 | 2.3 | 1.48749 / 70.23 | element 8 |
| 18 | -44.558 | 0.55 | 2.0033 / 28.27 | element 9 |
| 19 | 4.23 | d19 | air |  |
| 20 | 14.974 | 2.12 | 1.52542 / 55.78 | element 10 |
| 21 | -22.702 | d21 | air | asphere |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.30509E-06 | -5.05697E-06 | 3.19905E-07 | -7.90084E-09 |
| 6 | 0 | 6.4677E-05 | -3.26766E-06 | 2.27854E-07 | -5.97274E-09 |
| 7 | 0 | -2.04372E-04 | 2.19114E-05 | -6.67656E-08 | -1.55429E-08 |
| 8 | 0 | -3.1425E-04 | 2.31616E-05 | 4.37604E-07 | -3.72953E-08 |
| 13 | 0 | -2.87575E-04 | -1.45256E-05 | 1.95189E-06 | -6.50435E-08 |
| 14 | 0 | 3.80915E-04 | -1.07738E-05 | 1.66012E-06 | -4.60116E-08 |
| 21 | 0 | 3.9878E-05 | -2.7656E-05 | 1.66259E-06 | -3.70991E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.38 | mm | 0.0175 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.135 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.37 | mm | 0.0375 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.36 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.40755), `bf_2` (calculated 4.38771): printed BF is the
  sum of the printed spacings (plates t/n); paraxial focus differs by about 0.02-0.03.
