# Zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.22 to 6

- lens: US7859765B2/example-2
- source: US7859765B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.22 to 6
- half_field_deg: 33.4 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.22 to 6, with a half field of 33.4 to 11.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.22 | 33.395 | 0.6 | 12.14 | 9.38 | 0.9 |
| 2 | 10.9 | 4.26 | 18.835 | 3.29 | 5.6 | 8.05 | 6.08 |
| 3 | 18.61 | 6 | 11.05 | 0.6 | 1.5 | 7.22 | 13.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.06 | 7.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 21.209 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -31.55 | d4 | air | asphere |
| 5 | -11.016 | 0.8 | 1.883 / 40.76 | element 3 |
| 6 | 13.255 | 1.54 | 1.82114 / 24.06 | element 4 |
| 7 | -39.143 | d7 | air | asphere |
| 8 | infinity | -0.5 | air | stop |
| 9 | 4.97 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 22.888 | 0.58 | 1.84666 / 23.78 | element 6 |
| 11 | 7.309 | 2.5 | 1.59201 / 67.02 | element 7 |
| 12 | -200.331 | d12 | air | asphere |
| 13 | -7.21 | 1 | 1.497 / 81.54 | element 8, asphere |
| 14 | -11.462 | d14 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.778 | 1.5314E-04 | -1.85187E-06 | 8.77509E-08 | -1.31368E-09 |
| 3 | 0 | -1.04142E-03 | -2.26093E-05 | -1.10204E-06 | 0 |
| 4 | 0 | -5.76267E-04 | -2.99028E-05 | -4.64492E-07 | 9.30735E-09 |
| 7 | 0 | -9.75685E-05 | 5.99005E-06 | -5.52928E-07 | 2.30371E-08 |
| 9 | 0 | -2.12306E-04 | 1.61498E-06 | 1.84162E-07 | 0 |
| 12 | 0 | 1.97988E-03 | 3.82461E-05 | 1.14127E-05 | 0 |
| 13 | -6.478 | -2.11125E-03 | 9.00702E-05 | -3.77657E-06 | 7.39411E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.52 | mm | 0.00608 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.395 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.69 | mm | 0.0268 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.32 | mm | 0.0573 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
