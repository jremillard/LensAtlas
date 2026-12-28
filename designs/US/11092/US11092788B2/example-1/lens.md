# Wide-angle lens, 11 elements, 8.307 mm, f/1.85

- lens: US11092788B2/example-1
- source: US11092788B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.307
- f_number: 1.85
- half_field_deg: 52.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 2 aspheric surfaces. The focal length is 8.307 mm at f/1.85, with a half field
of 52.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.01414 | 0.99 | 1.95375 / 32.32 | element 1 |
| 2 | 13.21044 | 2.69 | air |  |
| 3 | 18.80483 | 1.21 | 1.91083 / 35.26 | element 2 |
| 4 | 10.76444 | 3.19 | air |  |
| 5 | 28.4207 | 1.6 | 1.58135 / 59.4 | element 3, asphere |
| 6 | 9.40102 | 4.03 | air | asphere |
| 7 | infinity | 3.63 | 1.48749 / 70.42 | element 4 |
| 8 | 13.75262 | 1.41 | air |  |
| 9 | 21.79808 | 5.33 | 1.60342 / 38.01 | element 5 |
| 10 | -113.93623 | 0.2 | air |  |
| 11 | 28.52005 | 6.58 | 1.62005 / 36.35 | element 6 |
| 12 | -21.98843 | 6.43 | air |  |
| 13 | infinity | 4.06 | air | stop |
| 14 | -42.07139 | 2.97 | 1.95375 / 32.32 | element 7 |
| 15 | 16.619 | 4.31 | 1.53775 / 74.7 | element 8 |
| 16 | -16.619 | 0.2 | air |  |
| 17 | 61.56997 | 5.4 | 1.53775 / 74.7 | element 9 |
| 18 | -11.589 | 1.88 | 1.91083 / 35.26 | element 10 |
| 19 | -23.92552 | 0.2 | air |  |
| 20 | 49.91389 | 6.67 | 1.48749 / 70.42 | element 11 |
| 21 | -22.23213 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 8.733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.2046691E-18 | 9.3019521E-04 | -2.6660648E-04 | 5.926174E-05 | -5.6476448E-06 | -1.2576443E-06 | 3.1331558E-07 |
| 6 | 0 | 2.2888713E-17 | 1.1123324E-03 | -4.1617168E-04 | 8.446589E-05 | -2.2416834E-06 | -2.5102331E-06 | 1.6018785E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | 9.977385E-09 | -8.1092582E-09 | 2.7716769E-10 | 1.1227093E-10 | -7.6256237E-12 | -8.6296256E-13 | 7.7451525E-14 |
| 6 | 6.0424532E-08 | -5.1746091E-09 | -8.3613188E-10 | 7.7626188E-11 | 7.1833497E-12 | -6.2029402E-13 | -4.0573836E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 5 | 3.4697903E-15 | -3.6855671E-16 | -5.6936564E-18 | 6.8283373E-19 |
| 6 | 2.5548125E-15 | 1.4947384E-16 | -4.2753154E-18 | -2.7343114E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.307 | mm | 0.0332 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.392 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.6 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
