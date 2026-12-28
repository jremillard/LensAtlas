# Camera lens, 11 elements, 35.019 mm, f/1.45

- lens: US11500184B2/example-1
- source: US11500184B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.019
- f_number: 1.45
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 35.019 mm at f/1.45, with a half field of
22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.5 | 1.48749 / 70.24 | element 1 |
| 2 | 27.08 | 9.43 | air |  |
| 3 | 28.57 | 3.87 | 2.001 / 29.13 | element 2 |
| 4 | 127.7 | 0.2 | air |  |
| 5 | 26.55 | 5.01 | 1.883 / 40.8 | element 3 |
| 6 | -127.27 | 1.35 | 1.85896 / 22.73 | element 4 |
| 7 | 13.72 | 0.2 | air |  |
| 8 | 14.21 | 2.32 | 2.001 / 29.13 | element 5 |
| 9 | 18.36 | 3.24 | air |  |
| 10 | infinity | 8.58 | air | stop |
| 11 | -12.43 | 1.3 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -17.95 | 0.2 | air | asphere |
| 13 | -69.89 | 5.35 | 1.53775 / 74.7 | element 7 |
| 14 | -10.61 | 1.3 | 1.6134 / 44.27 | element 8 |
| 15 | -27.01 | 0.2 | air |  |
| 16 | 339.74 | 1.3 | 1.85896 / 22.73 | element 9 |
| 17 | 39.05 | 6.51 | 1.883 / 39.22 | element 10 |
| 18 | -24.36 | 5.09 | air |  |
| 19 | -47.28 | 1.35 | 1.48749 / 70.24 | element 11 |
| 20 | 83.33 | 10 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.919 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 11 | -0.9 | 2.2849194E-04 | 1.8039575E-04 | -1.1922059E-04 | 7.120812E-05 | -1.1375884E-05 | -3.2893493E-06 | 1.2723526E-06 |
| 12 | -0.9 | 2.282312E-04 | 2.7607701E-04 | -2.611863E-04 | 2.2412115E-04 | -8.9844977E-05 | 1.4167565E-05 | 2.7262669E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 11 | 1.3543112E-07 | -1.7452373E-07 | 5.2693183E-08 | -9.1339288E-09 | 1.0214168E-09 | -8.1757915E-11 | 7.1153651E-12 |
| 12 | -1.933013E-06 | 4.8146815E-07 | -7.7171885E-08 | 1.1451196E-08 | -1.9878477E-09 | 3.1113347E-10 | -3.3311514E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 11 | -8.7328239E-13 | 8.6127011E-14 | -4.7011584E-15 | 1.0531121E-16 |
| 12 | 2.1010719E-12 | -5.9495564E-14 | -4.1495099E-16 | 4.7049942E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.019 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.766 | mm | 0.0511 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
