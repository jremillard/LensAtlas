# Camera lens, 8 elements, 27.31 mm, f/2.05

- lens: US8587880B2/example-3
- source: US8587880B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.31
- f_number: 2.05
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Small-size wide angle lens and camera
including the lens". It has 8 elements and 2 aspheric surfaces. The focal length is 27.31 mm at
f/2.05, with a half field of 27.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.476 | 0.91 | 1.801 / 35 | element 1 |
| 2 | 8.028 | 5.02 | 1.83481 / 42.7 | element 2 |
| 3 | 93.997 | 3.93 | air |  |
| 4 | infinity | 3.29 | air | stop |
| 5 | -16.894 | 2.3 | 1.83481 / 42.7 | element 3 |
| 6 | -12.627 | 0.49 | air |  |
| 7 | -9.794 | 0.91 | 1.5927 / 35.3 | element 4 |
| 8 | 13.214 | 7.08 | 1.83481 / 42.7 | element 5 |
| 9 | -16.648 | 0.5 | air |  |
| 10 | 377.96 | 3.59 | 1.6935 / 53.2 | element 6, asphere |
| 11 | -553.78 | 3.99 | air | asphere |
| 12 | -13.326 | 1.1 | 1.76182 / 26.5 | element 7 |
| 13 | -28.134 | 0.2 | air |  |
| 14 | 27.317 | 2.49 | 1.83481 / 42.7 | element 8 |
| 15 | 38.133 | 2.8 | air |  |
| 16 | infinity | 2.33 | 1.5168 / 64.2 |  |
| 17 | infinity | 4.053477 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | -6.6965837E-04 | 3.931365E-04 | -1.3659964E-04 | 2.1878484E-05 | -1.3010332E-06 | -5.7622762E-08 | 6.1319096E-10 |
| 11 | -1 | -1.5416151E-03 | 2.0514481E-03 | -1.5595949E-03 | 6.9343117E-04 | -1.7579514E-04 | 2.2938492E-05 | -1.2474966E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 5.2758464E-10 | 6.2675907E-11 | 2.2249927E-12 | -4.5830779E-13 | -7.62275E-14 | -6.9575454E-15 | -3.8512124E-16 |
| 11 | 1.7599233E-07 | -6.314183E-08 | 5.2062503E-09 | 6.6786641E-10 | -9.4598795E-11 | -3.2251128E-12 | 5.9849831E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -8.3667533E-17 | 1.1460958E-17 | 9.5111154E-18 | -8.8840709E-19 |
| 11 | 2.3319415E-14 | -1.1807126E-15 | -3.5026568E-16 | 1.8755592E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.31 | mm | 0.109 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 8.38 | mm | 0.0335 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.6 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
