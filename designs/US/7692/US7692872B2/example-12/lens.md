# Zoom lens, 9 elements, 5.15 to 48.87 mm, f/3.36 to 5.96

- lens: US7692872B2/example-12
- source: US7692872B2
- example: Numerical Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.15 to 48.87
- f_number: 3.36 to 5.96
- half_field_deg: 40.73 to 4.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.15 to 48.87 mm at f/3.36
to 5.96, with a half field of 40.73 to 4.61 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.36 | 40.73 | 0.31 | 15.45 | 3.78 | 4.54 |
| 2 | 8.81 | 4.23 | 24.255 | 3.41 | 11.12 | 8.22 | 4.04 |
| 3 | 15.79 | 4.74 | 13.795 | 8.39 | 7.82 | 11.82 | 4.06 |
| 4 | 28.07 | 5.31 | 7.93 | 12.52 | 4.28 | 14.78 | 5.18 |
| 5 | 48.87 | 5.96 | 4.605 | 16.07 | 1.69 | 17.43 | 3.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.671 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.396 | 3.45 | 1.7725 / 49.6 | element 2 |
| 3 | -1488.59 | d3 | air | asphere |
| 4 | 1299.471 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.672 | 2.32 | air | asphere |
| 6 | 104.804 | 2.16 | 1.92286 / 20.88 | element 4 |
| 7 | -11.068 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 28.36 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.896 | 2.31 | 1.497 / 81.54 | element 6, asphere |
| 11 | -14.013 | 0.1 | air | asphere |
| 12 | 5.674 | 1.29 | 1.83215 / 52.64 | element 7 |
| 13 | 7.987 | 0.49 | 2.0033 / 28.27 | element 8 |
| 14 | 3.398 | d14 | air |  |
| 15 | -181.101 | 2.51 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -11.855 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.972 | 4.13394E-06 | 4.63395E-08 | -6.50879E-10 | 2.90626E-12 |
| 4 | -0.111 | -6.14674E-05 | -3.33679E-07 | 2.92803E-08 | -2.45626E-10 |
| 5 | 0.413 | 3.81035E-05 | 2.66968E-06 | -4.09971E-07 | 1.54581E-09 |
| 8 | -4.603 | -3.96628E-04 | -3.58192E-06 | 3.21097E-07 | -1.28816E-08 |
| 10 | 0.157 | -1.15088E-03 | -2.04327E-05 | -1.90641E-06 | 5.82253E-08 |
| 11 | -0.203 | 4.53698E-04 | 5.77349E-06 | -2.08968E-06 | 1.93213E-07 |
| 15 | 0 | -2.25008E-04 | 1.13444E-05 | 2.19589E-08 | -4.77186E-09 |
| 16 | 0 | -1.39272E-04 | 9.25184E-07 | 4.18731E-07 | -9.51364E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.73 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.03 | mm | 0.0241 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 8.81 | mm | 0.0352 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.255 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.53 | mm | 0.0221 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 15.79 | mm | 0.0632 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.795 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.55 | mm | 0.0222 | printed | TABLE-US-00012 or the text next to it |
| f_4 | focal length | position 4 | 28.07 | mm | 0.112 | printed | TABLE-US-00012 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.93 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.67 | mm | 0.0267 | printed | TABLE-US-00012 or the text next to it |
| f_5 | focal length | position 5 | 48.87 | mm | 0.195 | printed | TABLE-US-00012 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.605 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.91 | mm | 0.0244 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_5` (calculated 4.93531): printed BF equals the table spaces with plates in
  air (total lens length adds up); the paraxial focus of the rounded data differs slightly.
