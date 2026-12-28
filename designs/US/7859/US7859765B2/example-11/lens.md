# Zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.45 to 6

- lens: US7859765B2/example-11
- source: US7859765B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.45 to 6
- half_field_deg: 33.49 to 11.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.45 to 6, with a half field of 33.49 to 11.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.45 | 33.495 | 0.4 | 14.56 | 3.74 | 9 |
| 2 | 10.93 | 4.48 | 18.85 | 3.5 | 6.66 | 5.46 | 12.07 |
| 3 | 18.61 | 6 | 11.025 | 1.68 | 1.8 | 13.13 | 11.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 9.112 | 1.21 | air |  |
| 3 | infinity | 6.1 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 43.613 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -20.721 | d6 | air | asphere |
| 7 | -14.328 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 12.319 | 1.54 | 1.82114 / 24.06 | element 4 |
| 9 | -94.067 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.609 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 12 | 6.847 | 0.6 | 1.84666 / 23.78 | element 6 |
| 13 | 4.464 | 2.5 | 1.59201 / 67.02 | element 7 |
| 14 | -248.323 | d14 | air | asphere |
| 15 | -37.147 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -3936.644 | d16 | air |  |
| 17 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.27 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.15101E-04 | -1.73342E-05 | -7.70234E-07 | 0 |
| 6 | 22.501 | -9.99274E-06 | 4.36337E-06 | -2.12295E-06 | 1.12329E-07 |
| 9 | 0 | 4.4128E-06 | 1.64793E-06 | -1.68116E-07 | 8.31726E-09 |
| 11 | 0 | -6.97115E-05 | 5.91045E-06 | -5.27998E-08 | 0 |
| 14 | 0 | 1.24098E-03 | 2.63151E-05 | 5E-06 | 0 |
| 15 | 0 | -1.48264E-04 | 4.5653E-05 | -5.99304E-06 | 2.96418E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.16 | mm | 0.0406 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.495 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 10.93 | mm | 0.0437 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.23 | mm | 0.0529 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.25 | mm | 0.049 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
