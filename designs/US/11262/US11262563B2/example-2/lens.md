# Camera lens, 8 elements, 23.553 mm, f/2.2

- lens: US11262563B2/example-2
- source: US11262563B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.553
- f_number: 2.2
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 23.553 mm at f/2.2, with a half field of 30.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.86309 | 0.91 | 1.66603 / 32.43 | element 1 |
| 2 | 10.503 | 2.77 | 1.883 / 39.22 | element 2 |
| 3 | 62.88959 | 0.8 | air |  |
| 4 | infinity | 6.6 | air | stop |
| 5 | -11.21771 | 0.53 | 1.81668 / 24.17 | element 3 |
| 6 | 39.06256 | 4.233 | 1.883 / 39.22 | element 4 |
| 7 | -18.72483 | 0.2 | air |  |
| 8 | 36.26884 | 5.8 | 1.8061 / 40.73 | element 5, asphere |
| 9 | -25.62334 | 1.05 | air | asphere |
| 10 | 149.93212 | 2.2 | 1.51633 / 64.06 | element 6, asphere |
| 11 | 58.82042 | 6.171 | air | asphere |
| 12 | -13.34841 | 0.6 | 1.53 / 49.37 | element 7 |
| 13 | -864.65562 | 0.12 | air |  |
| 14 | 79.35941 | 2 | 1.73227 / 57.41 | element 8 |
| 15 | infinity | 2.512 | air |  |
| 16 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 1.6705793E-05 | 5.1939541E-07 | -6.2527373E-09 | -3.2429676E-11 | 2.2492654E-12 | -2.6464418E-14 | 7.9958127E-17 |
| 9 | 0 | 7.827548E-05 | -1.6517835E-07 | 1.2406097E-09 | 9.0642044E-12 | 3.0987069E-14 | -1.4961496E-15 | 2.6318927E-18 |
| 10 | 0 | 3.3793623E-05 | -1.815253E-06 | 1.8048115E-08 | -4.6946102E-11 | 1.0605989E-13 | -8.5634348E-15 | 1.8405033E-16 |
| 11 | 0 | -1.6845284E-05 | -1.5047041E-06 | 2.1174211E-08 | -1.0806345E-10 | -4.047275E-13 | 6.4755033E-15 | 6.3886866E-17 |

| surface | A18 | A20 |
|---|---|---|
| 8 | 5.4706112E-19 | -3.1850412E-21 |
| 9 | 2.1442625E-19 | -1.4836551E-21 |
| 10 | -1.0905465E-18 | 1.1326509E-21 |
| 11 | -7.4471571E-19 | 1.665625E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.553 | mm | 0.0942 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from surface 15, plane plates counted as thickness / index |  | 3.869 | mm | 0.0155 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.8 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, surface
  of the back focus.
- The printed Bf is measured in air from the flat rear face of the last lens (surface 15).
