# Zoom lens, 7 elements, 5.13 to 49.41 mm, f/3.5 to 5.7

- lens: US8964304B2/example-6
- source: US8964304B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.13 to 49.41
- f_number: 3.5 to 5.7
- half_field_deg: 37.76 to 4.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 7 elements and 8 aspheric surfaces. The focal length is 5.13 to 49.41 mm at
f/3.5 to 5.7, with a half field of 37.76 to 4.46 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.5 | 37.76 | 1.34 | 19.84 | 5.96 | 4.48 |
| 2 | 8.9 | 4.01 | 24.58 | 4.48 | 10.32 | 5.86 | 7.07 |
| 3 | 26.79 | 5.09 | 8.25 | 17.49 | 2.03 | 7.44 | 11.04 |
| 4 | 49.41 | 5.7 | 4.46 | 24.62 | 0.4 | 15.66 | 6.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.262 | 0.7 | 1.84666 / 23.9 | element 1 |
| 2 | 16.844 | 3.06 | 1.804 / 46.6 | element 2 |
| 3 | 150.087 | d3 | air | asphere |
| 4 | -40.484 | 0.7 | 1.864 / 40.6 | element 3, asphere |
| 5 | 5.803 | 1.83 | air | asphere |
| 6 | 9.178 | 1.31 | 2.10205 / 16.8 | element 4 |
| 7 | 14.454 | d7 | air | asphere |
| 8 | 5.513 | 1.16 | 1.6779 / 54.9 | element 5, asphere |
| 9 | -46.36 | 0.6 | air | asphere |
| 10 | infinity | 0.6 | air | stop |
| 11 | 5.534 | 0.5 | 2.10205 / 16.8 | element 6 |
| 12 | 3.764 | d12 | air |  |
| 13 | 15.809 | 1.35 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -422.956 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 3 | 5.45871 | 0 | 6.38273E-07 | 0 | 1.74801E-09 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 1.3514E-06 | 8.36127E-10 | -2.32185E-10 | 0 |
| 5 | -0.50547 | -3.87527E-05 | -7.27741E-05 | -2.11132E-07 | 3.73182E-06 | -2.45799E-07 | 1.76529E-08 | -3.51746E-10 |
| 7 | -0.0469102 | 0 | 1.74746E-05 | 0 | -5.42923E-09 | -1.60151E-08 | 0 | 0 |
| 8 | -1.18954 | 0 | -7.91658E-06 | 0 | 6.32232E-06 | 8.48089E-09 | -1.47795E-06 | 0 |
| 9 | 0 | 0 | -2.93614E-04 | 0 | 5.36578E-05 | -1.59915E-05 | 0 | 0 |
| 13 | 0.718687 | -8.55082E-05 | -2.42564E-04 | 0 | 1.56748E-05 | -1.10692E-06 | 6.15634E-08 | -1.35784E-09 |
| 14 | 0 | 0 | -2.29158E-04 | 0 | 5.37351E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.52 | mm | 0.0221 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.76 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.11 | mm | 0.0324 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 26.79 | mm | 0.107 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.08 | mm | 0.0483 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 49.41 | mm | 0.198 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 7.09 | mm | 0.0284 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
