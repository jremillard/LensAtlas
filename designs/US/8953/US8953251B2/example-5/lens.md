# Zoom lens, 12 elements, 5.16 to 68.01 mm, f/3.5 to 5.77

- lens: US8953251B2/example-5
- source: US8953251B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 68.01
- f_number: 3.5 to 5.77
- half_field_deg: 33.18 to 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 12 elements and 4 aspheric surfaces. The focal length is 5.16 to 68.01 mm at
f/3.5 to 5.77, with a half field of 33.18 to 3.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.5 | 33.18 | 0.52 | 5.57 | 17.86 | 3.13 | 8.86 | 5.63 |
| 2 | 11.56 | 4.68 | 18.53 | 3.74 | 4.04 | 7.16 | 13.83 | 7.97 | 6.51 |
| 3 | 68.01 | 5.77 | 3.26 | 17.8 | 0.74 | 2.05 | 18.94 | 10.84 | 3.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.309 | 0.88 | 1.84666 / 23.9 | element 1 |
| 2 | 20.147 | 4.38 | 1.48749 / 70.2 | element 2 |
| 3 | 380.756 | 0.06 | air |  |
| 4 | 21.774 | 2.63 | 1.7725 / 49.6 | element 3 |
| 5 | 113.71 | d5 | air |  |
| 6 | 127.756 | 0.88 | 1.85135 / 40.1 | element 4 |
| 7 | 5.971 | 3.25 | air | asphere |
| 8 | -14.727 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 18.733 | 0.19 | air |  |
| 10 | 13.172 | 1.88 | 1.95906 / 17.5 | element 6 |
| 11 | -127.366 | d11 | air |  |
| 12 | infinity | 8.13 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.13 | air | stop |
| 15 | 8.21 | 2.38 | 1.76802 / 49.2 | element 7, asphere |
| 16 | 155.976 | 0.19 | air | asphere |
| 17 | 10.276 | 0.63 | 1.90366 / 31.3 | element 8 |
| 18 | 6.106 | 1.75 | air |  |
| 19 | -210.706 | 3.25 | 1.58313 / 59.4 | element 9, asphere |
| 20 | -4.782 | 0.5 | 1.834 / 37.2 | element 10 |
| 21 | -10.679 | 0.75 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | -51.132 | 0.5 | 1.883 / 40.8 | element 11 |
| 24 | -624.457 | d24 | air |  |
| 25 | 16.874 | 2.63 | 1.48749 / 70.2 | element 12 |
| 26 | -34.455 | d26 | air |  |
| 27 | infinity | 0.38 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.63 | air |  |
| 29 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.075215 | -3.93686E-05 | 8.95884E-06 | -6.16794E-07 | 2.30798E-08 |
| 15 | 0.0862579 | -2.06264E-04 | -2.03365E-06 | -2.51572E-07 | 1.20108E-10 |
| 16 | 0 | -5.65666E-05 | 1.02907E-06 | -6.23153E-07 | 1.47642E-08 |
| 19 | 0 | 2.26845E-04 | 1.29837E-05 | -6.9495E-07 | 4.57693E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.18 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.56 | mm | 0.0462 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.53 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 68.01 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.26 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 0.434375), `bf_2` (calculated 0.404015), `bf_3` (calculated
  0.31631): printed BF 0.50 is just the last tabulated spacing to the image plane, not a computed
  paraxial focus, which lies short of it at this position.
- **Doubtful values** `ih_1` (calculated 2.98748), `ih_2` (calculated 3.75745): the printed height
  is that without distortion.
