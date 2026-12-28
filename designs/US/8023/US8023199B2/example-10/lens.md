# Zoom lens, 7 elements, 4.53 to 21.74 mm, f/3.5 to 6

- lens: US8023199B2/example-10
- source: US8023199B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 21.74
- f_number: 3.5 to 6
- half_field_deg: 46.03 to 9.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 10 aspheric surfaces. The focal length is 4.53 to 21.74 mm at
f/3.5 to 6, with a half field of 46.03 to 9.49 degrees. The table gives 3 positions.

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
| 1 | 4.53 | 3.5 | 46.035 | 19.57 | 3.4 | 4.24 |
| 2 | 9.8 | 4.75 | 21.195 | 7.3 | 7.44 | 5.33 |
| 3 | 21.74 | 6 | 9.49 | 1.5 | 21.56 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.134 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.7 | 1.52 | air | asphere |
| 3 | 10 | 2 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 19.715 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.585 | 2 | 1.691 / 54.82 | element 3, asphere |
| 7 | -23.851 | 0.1 | air | asphere |
| 8 | 102.158 | 1.75 | 1.83481 / 42.71 | element 4 |
| 9 | 26.425 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 4.922 | 0.6 | air |  |
| 11 | 6.856 | 1.8 | 1.497 / 81.54 | element 6, asphere |
| 12 | -16.833 | d12 | air | asphere |
| 13 | 20.501 | 0.86 | 1.497 / 81.54 | element 7, asphere |
| 14 | 19.414 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.01525E-04 | -1.05131E-05 | 4.56206E-08 | 0 |
| 2 | -3.135 | 1.40211E-03 | 4.07568E-06 | 5.95034E-08 | -8.0456E-09 |
| 3 | 0 | -4.11128E-05 | 0 | 0 | 0 |
| 4 | 0 | 1.00636E-04 | -6.3929E-06 | -3.88316E-08 | 0 |
| 6 | -0.503 | -5.04468E-05 | 3.99543E-05 | -6.91907E-06 | 7.546E-07 |
| 7 | 0 | 4.43178E-04 | 3.59271E-05 | -7.84938E-06 | 1.06221E-06 |
| 11 | 0 | -1.75199E-05 | -1.50346E-05 | 2.47379E-06 | 0 |
| 12 | 0 | -2.30795E-05 | 4.2338E-06 | 6.32128E-07 | 0 |
| 13 | 0 | 4.16931E-05 | -3.12374E-06 | 1.56048E-07 | 0 |
| 14 | 0 | 1.01805E-03 | -2.11784E-05 | 1.32318E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.52 | mm | 0.0221 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.035 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.62 | mm | 0.0265 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.28 | mm | 0.0171 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.31697): printed BF 4.28 is the air-converted sum of the
  tele spaces; the paraxial focus of the rounded table is at 4.317.
