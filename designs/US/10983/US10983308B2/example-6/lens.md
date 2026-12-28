# Camera lens, 4 elements, 3.38 mm, f/1.99

- lens: US10983308B2/example-6
- source: US10983308B2
- example: Numerical Example 6, TABLE-US-00021 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 1.99
- half_field_deg: 36.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 4 elements and 2 aspheric surfaces. The focal length is 3.38 mm at
f/1.99, with a half field of 36.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5772 | 1 | 1.6393 / 44.9 | element 1 |
| 2 | 2.5907 | 4.9 | air |  |
| 3 | infinity | 0.3 | air | stop |
| 4 | 3.8221 | 4 | 1.59201 / 67 | element 2, asphere |
| 5 | -6.1818 | 0.1 | air | asphere |
| 6 | 5.1774 | 2 | 1.59349 / 67 | element 3 |
| 7 | -4.4485 | 0.1 | air |  |
| 8 | -3.986 | 1.5 | 1.84666 / 23.8 | element 4 |
| 9 | 6.8981 | 1.4345 | air |  |
| 10 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.140809 | -6.95165E-04 | 1.01462E-04 | 2.86248E-05 | -4.81581E-06 | -6.73104E-07 | 4.45934E-08 |
| 5 | -9.26963 | 8.17404E-04 | 4.6616E-04 | -5.12519E-05 | 2.80953E-05 | 9.69853E-07 | -6.4677E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.56 deg | 2.2303 | mm | 0.0446 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
