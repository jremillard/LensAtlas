# Zoom lens, 13 elements, 3.8 to 38 mm, f/1.8 to 3

- lens: US9081170B2/example-3
- source: US9081170B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 38
- f_number: 1.8 to 3
- half_field_deg: 38.29 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 3.8 to 38 mm at
f/1.8 to 3, with a half field of 38.29 to 4.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.8 | 38.29 | 0.75 | 22.47 | 10.45 | 1.73 | 3.46 | 5.22 |
| 2 | 9.51 | 2.69 | 17.59 | 9.9 | 13.33 | 6.7 | 5.48 | 5.51 | 3.18 |
| 3 | 38 | 3 | 4.51 | 20.72 | 2.5 | 2.33 | 9.86 | 4.17 | 4.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.055 | 1.35 | 1.84666 / 23.9 | element 1 |
| 2 | 29.662 | 4.59 | 1.60311 / 60.6 | element 2 |
| 3 | -302.015 | 0.18 | air |  |
| 4 | 24.67 | 2.4 | 1.7725 / 49.6 | element 3 |
| 5 | 67.257 | d5 | air |  |
| 6 | -186.802 | 0.8 | 1.85135 / 40.1 | element 4 |
| 7 | 6.995 | 3.23 | air | asphere |
| 8 | -18.143 | 0.55 | 1.6968 / 55.5 | element 5 |
| 9 | 39.328 | 0.93 | air |  |
| 10 | 21.495 | 1.55 | 1.94595 / 18 | element 6 |
| 11 | 2692.752 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.678 | 4.44 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -29.078 | 1.42 | air | asphere |
| 15 | 49.086 | 0.55 | 1.76182 / 26.5 | element 8 |
| 16 | 8.834 | 0.67 | air |  |
| 17 | 12.749 | 2.75 | 1.59282 / 68.6 | element 9 |
| 18 | -22.958 | d18 | air |  |
| 19 | -34.276 | 0.65 | 1.65844 / 50.9 | element 10 |
| 20 | 11.509 | 0.9 | 1.94595 / 18 | element 11 |
| 21 | 14.671 | d21 | air |  |
| 22 | 12.682 | 0.5 | 2.00272 / 19.3 | element 12 |
| 23 | 7.479 | 2.91 | 1.804 / 46.6 | element 13 |
| 24 | -39.827 | d24 | air |  |
| 25 | infinity | 1.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.201319 | -6.62594E-05 | 3.81953E-06 | -8.8787E-08 |
| 13 | 0.00128488 | -1.06484E-04 | 3.28848E-07 | -5.96025E-09 |
| 14 | 3.61267 | 1.53763E-04 | 4.38509E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.91 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.29 deg, position 1 | 2.55 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.51 | mm | 0.038 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.87 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.21 | mm | 0.0248 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
