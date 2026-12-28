# Zoom lens, 13 elements, 4.42 to 208 mm, f/3.5 to 7.07

- lens: US9069156B2/example-4
- source: US9069156B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 208
- f_number: 3.5 to 7.07
- half_field_deg: 37.01 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.42 to 208 mm at f/3.5
to 7.07, with a half field of 37.01 to 1.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.5 | 37.01 | 0.78 | 35.95 | 9.99 | 2.98 | 4.69 | 10.8 |
| 2 | 12.67 | 5 | 17 | 14.02 | 17.16 | 1.81 | 4.99 | 5.91 | 18.21 |
| 3 | 208 | 7.07 | 1.07 | 60.14 | 1.31 | 0.09 | 8.58 | 26.52 | 10.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.809 | 1.8 | 1.91082 / 35.3 | element 1 |
| 2 | 49.682 | 5.14 | 1.497 / 81.5 | element 2 |
| 3 | -172.691 | 0.18 | air |  |
| 4 | 40.799 | 3.19 | 1.497 / 81.5 | element 3 |
| 5 | 125.399 | d5 | air |  |
| 6 | 264.824 | 0.95 | 1.883 / 40.8 | element 4 |
| 7 | 8.654 | 4.75 | air |  |
| 8 | -34.29 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 29.514 | 0.2 | air |  |
| 10 | 17.261 | 2.03 | 1.95906 / 17.5 | element 6 |
| 11 | 68.338 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.682 | 2.55 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -1301.722 | 1.88 | air | asphere |
| 15 | 25.419 | 0.6 | 1.7725 / 49.6 | element 8 |
| 16 | 11.168 | 0.32 | air |  |
| 17 | 15.838 | 0.6 | 2.0033 / 28.3 | element 9 |
| 18 | 11.699 | 2.19 | 1.497 / 81.5 | element 10 |
| 19 | -26.225 | d19 | air |  |
| 20 | 27.27 | 0.7 | 1.91082 / 35.3 | element 11 |
| 21 | 16.857 | d21 | air |  |
| 22 | 22.14 | 2.7 | 1.7725 / 49.6 | element 12 |
| 23 | -20.954 | 0.6 | 1.91082 / 35.3 | element 13 |
| 24 | -323.774 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.0053 | 1.06429E-05 | 3.26152E-07 | 9.58317E-09 | 2.62605E-10 |
| 14 | -546043 | -1.36233E-05 | 1.09625E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.63 | mm | 0.0465 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.67 | mm | 0.0507 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.04 | mm | 0.0762 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 208 | mm | 0.832 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.1 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
