# Zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6

- lens: US8023199B2/example-6
- source: US8023199B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 21.56
- f_number: 3.5 to 6
- half_field_deg: 45.23 to 10.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.49 to 21.56 mm at f/3.5
to 6, with a half field of 45.23 to 10.24 degrees. The table gives 3 positions.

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
| 1 | 4.49 | 3.5 | 45.23 | 14.92 | 1.23 | 3.37 |
| 2 | 9.8 | 5.44 | 21.745 | 6.16 | 8.08 | 2.55 |
| 3 | 21.56 | 6 | 10.24 | 1.5 | 20.52 | 2.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.865 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.577 | 1.8 | air | asphere |
| 3 | 9.48 | 2 | 2.0017 / 20.6 | element 2 |
| 4 | 18.105 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.349 | 2 | 1.76802 / 49.24 | element 3, asphere |
| 7 | -42.129 | 0.1 | air | asphere |
| 8 | 10.657 | 1.75 | 1.7725 / 49.6 | element 4 |
| 9 | -5.835 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 4.269 | 0.6 | air |  |
| 11 | 6.623 | 1.1 | 1.497 / 81.54 | element 6, asphere |
| 12 | 9.614 | d12 | air | asphere |
| 13 | 73.671 | 1.4 | 1.85135 / 40.1 | element 7 |
| 14 | -15.796 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.67543E-04 | -3.19659E-06 | 5.23731E-09 | 0 |
| 2 | -3.135 | 1.59061E-03 | -1.99516E-05 | 8.78972E-07 | -1.5776E-08 |
| 6 | -0.009 | -3.60051E-04 | 2.49613E-05 | -6.08935E-06 | 7.546E-07 |
| 7 | 0 | 1.8612E-04 | 2.61785E-05 | -4.67752E-06 | 1.01515E-06 |
| 11 | 0 | -1.32642E-03 | -1.4523E-04 | 0 | 0 |
| 12 | 0 | 6.47255E-04 | 6.74404E-06 | 0 | 0 |
| 14 | 0 | 2.0493E-04 | -1.01224E-05 | 1.83143E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.66 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.23 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.84 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 21.56 | mm | 0.0862 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.86 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 3.87575): printed BF 3.86 is the air-converted sum of the
  tele spaces; the paraxial focus of the rounded table is at 3.876.
