# Zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.43 to 6

- lens: US7859765B2/example-15
- source: US7859765B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.43 to 6
- half_field_deg: 33.52 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.43 to 6, with a half field of 33.52 to 11.1 degrees. The table gives 3 positions.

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
| 1 | 6.46 | 3.43 | 33.525 | 0.4 | 14.32 | 5.37 | 7.9 |
| 2 | 10.9 | 4.43 | 18.975 | 3.4 | 6.23 | 8.35 | 10.01 |
| 3 | 18.61 | 6 | 11.095 | 0.5 | 1.8 | 19.83 | 5.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 9.152 | 1.21 | air |  |
| 3 | infinity | 6.5 | 1.883 / 40.76 | element 2 |
| 4 | -1000 | 0.2 | air |  |
| 5 | 51.283 | 1.5 | 1.8061 / 40.92 | element 3, asphere |
| 6 | -21.625 | d6 | air | asphere |
| 7 | -15.169 | 0.8 | 1.883 / 40.76 | element 4 |
| 8 | 11.431 | 1.54 | 1.82114 / 24.06 | element 5 |
| 9 | -89.018 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.63 | 2.3 | 1.58313 / 59.38 | element 6, asphere |
| 12 | 7.689 | 0.6 | 1.84666 / 23.78 | element 7 |
| 13 | 4.717 | 2.5 | 1.59201 / 67.02 | element 8 |
| 14 | 562.504 | d14 | air | asphere |
| 15 | -7.272 | 1 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -7.839 | d16 | air |  |
| 17 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.27 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.7749E-04 | -1.55278E-05 | -6.83985E-07 | 0 |
| 6 | 23.898 | 4.7395E-05 | -1.10132E-06 | -1.3805E-06 | 7.82556E-08 |
| 9 | 0 | -2.27353E-05 | 5.04715E-06 | -4.74407E-07 | 1.83306E-08 |
| 11 | 0 | -3.96094E-05 | 5.49406E-06 | -1.74382E-08 | 0 |
| 14 | 0 | 1.28142E-03 | 2.91554E-05 | 5E-06 | 0 |
| 15 | 0 | -1.21219E-04 | 4.2844E-05 | -4.23539E-06 | 1.57593E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.19 | mm | 0.0368 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.525 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.29 | mm | 0.0452 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.14 | mm | 0.0286 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
