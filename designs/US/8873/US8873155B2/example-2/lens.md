# Zoom lens, 11 elements, 6.24 to 29.89 mm, f/1.8 to 2.6

- lens: US8873155B2/example-2
- source: US8873155B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.24 to 29.89
- f_number: 1.8 to 2.6
- half_field_deg: 37.26 to 8.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 3 aspheric surfaces. The focal length is 6.24 to 29.89 mm at f/1.8
to 2.6, with a half field of 37.26 to 8.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.24 | 1.8 | 37.26 | 0.69 | 17.65 | 3.71 | 5.38 |
| 2 | 13.38 | 2.1 | 19.48 | 7.8 | 5.08 | 3.66 | 9.46 |
| 3 | 29.89 | 2.6 | 8.83 | 17.49 | 0.6 | 12.74 | 9.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.118 | 1 | 1.95906 / 17.5 | element 1 |
| 2 | 20.642 | 5.31 | 1.883 / 40.8 | element 2 |
| 3 | 85.837 | d3 | air |  |
| 4 | 44.702 | 0.7 | 1.91082 / 35.3 | element 3 |
| 5 | 8.129 | 5.02 | air |  |
| 6 | -31.25 | 0.5 | 1.6516 / 58.5 | element 4 |
| 7 | 22.121 | 1.41 | air |  |
| 8 | 18.405 | 1.7 | 2.10205 / 16.8 | element 5 |
| 9 | 41.248 | d9 | air |  |
| 10 | 12.509 | 2.86 | 1.7725 / 49.5 | element 6, asphere |
| 11 | -31.063 | 0.9 | air | asphere |
| 12 | infinity | 0.9 | air | stop |
| 13 | 14.758 | 2.29 | 1.59522 / 67.7 | element 7, asphere |
| 14 | -25.169 | 0.5 | 1.85478 / 24.8 | element 8 |
| 15 | 9.512 | 1.76 | air |  |
| 16 | -13.012 | 1.72 | 1.497 / 81.5 | element 9 |
| 17 | -8.103 | d17 | air |  |
| 18 | 17.073 | 2.75 | 1.91082 / 35.3 | element 10 |
| 19 | -66.87 | 0.5 | 1.95906 / 17.5 | element 11 |
| 20 | 84.668 | d20 | air |  |
| 21 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.725807 | -1.37243E-04 | -8.01701E-07 | 2.27348E-08 | -1.21095E-10 |
| 11 | 0 | -2.76945E-05 | 2.79454E-06 | -1.45975E-08 | 0 |
| 13 | 0 | -2.0987E-04 | 5.04476E-06 | -8.20527E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.24 | mm | 0.025 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.61 | mm | 0.0264 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.26 deg, position 1 | 4.28 | mm | 0.0856 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.38 | mm | 0.0535 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.69 | mm | 0.0428 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 29.89 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.44 | mm | 0.0418 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
