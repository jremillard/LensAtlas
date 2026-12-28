# Zoom lens, 9 elements, 6.46 to 18.7 mm, f/3.42 to 6

- lens: US7859765B2/example-7
- source: US7859765B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.7
- f_number: 3.42 to 6
- half_field_deg: 34.23 to 11.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.7 mm at f/3.42
to 6, with a half field of 34.23 to 11.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.42 | 34.23 | 0.4 | 12.74 | 9.88 | 1.15 |
| 2 | 10.9 | 4.41 | 19.2 | 3.46 | 4.99 | 10.29 | 5.43 |
| 3 | 18.7 | 6 | 11.07 | 0.5 | 0.6 | 11.3 | 11.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.90366 / 31.32 | element 1 |
| 2 | 9.474 | 1.3 | air | asphere |
| 3 | infinity | 6.1 | 1.883 / 40.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 214.997 | 1.37 | 1.80139 / 45.45 | element 2, asphere |
| 6 | -15.441 | d6 | air | asphere |
| 7 | -14.08 | 0.7 | 1.898 / 34.01 | element 3 |
| 8 | -23.787 | 0.3 | air |  |
| 9 | -46.122 | 0.7 | 1.883 / 40.76 | element 4 |
| 10 | 7.919 | 1.54 | 1.82114 / 24.06 | element 5 |
| 11 | 730.111 | d11 | air | asphere |
| 12 | infinity | -0.5 | air | stop |
| 13 | 6.342 | 2.34 | 1.883 / 40.8 | element 6, asphere |
| 14 | 8 | 1 | air | asphere |
| 15 | 16.989 | 2.66 | 1.60738 / 56.81 | element 7 |
| 16 | -5.076 | 0.6 | 1.92286 / 20.88 | element 8 |
| 17 | -10.13 | d17 | air |  |
| 18 | -4.872 | 2 | 1.497 / 81.54 | element 9, asphere |
| 19 | -7 | d19 | air |  |
| 20 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.235 | 1.93221E-04 | 3.57769E-06 | 3.7756E-07 | -1.36353E-08 |
| 5 | 0 | 4.74769E-04 | 4.43554E-07 | 9.55336E-07 | 0 |
| 6 | 0 | 3.03478E-04 | -5.80636E-06 | 1.15211E-06 | 0 |
| 11 | 0 | -8.91666E-05 | 1.03333E-05 | -8.97361E-07 | 3.17188E-08 |
| 13 | 0 | 2.27107E-04 | 2.64978E-06 | 8.96538E-07 | 0 |
| 14 | 0 | 9.16289E-04 | 2.65625E-06 | 3.86325E-06 | 3.51954E-09 |
| 18 | 0 | 3.14352E-04 | -1.45033E-05 | 4.52807E-06 | -2.48295E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.76 | mm | 0.00704 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.23 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.04 | mm | 0.0242 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 18.7 | mm | 0.0748 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.38 | mm | 0.0495 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
