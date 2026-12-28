# Zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.44 to 6

- lens: US7859765B2/example-14
- source: US7859765B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.44 to 6
- half_field_deg: 33.53 to 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.44 to 6, with a half field of 33.53 to 11.06 degrees. The table gives 3 positions.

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
| 1 | 6.46 | 3.44 | 33.53 | 0.4 | 14.01 | 4.88 | 7.9 |
| 2 | 10.9 | 4.45 | 18.945 | 3.37 | 6.19 | 7.99 | 9.64 |
| 3 | 18.61 | 6 | 11.06 | 0.5 | 1.8 | 16.06 | 8.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 9.344 | 1.18 | air |  |
| 3 | infinity | 6.5 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 50.714 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -21.604 | d6 | air | asphere |
| 7 | -15.086 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 11.246 | 1.54 | 1.82114 / 24.06 | element 4 |
| 9 | -107.602 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.589 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 12 | 8.235 | 0.6 | 1.84666 / 23.78 | element 6 |
| 13 | 4.936 | 2.5 | 1.59201 / 67.02 | element 7 |
| 14 | -321.369 | d14 | air | asphere |
| 15 | -15.87 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -22.081 | d16 | air |  |
| 17 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.52267E-04 | -2.41321E-05 | -5.09857E-07 | 0 |
| 6 | 25.185 | 7.80396E-05 | -4.41609E-06 | -1.67386E-06 | 1.09764E-07 |
| 9 | 0 | -2.27094E-05 | 4.97956E-06 | -5.1397E-07 | 2.18806E-08 |
| 11 | 0 | -7.4844E-05 | 7.22007E-06 | -8.53979E-08 | 0 |
| 14 | 0 | 1.2955E-03 | 3.33359E-05 | 5E-06 | 0 |
| 15 | 0 | -1.82701E-04 | 6.99789E-05 | -9.58644E-06 | 4.94067E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.22 | mm | 0.0369 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.53 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.96 | mm | 0.0438 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.15 | mm | 0.0406 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
