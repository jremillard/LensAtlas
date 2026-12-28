# Wide-angle lens, 7 elements, 4.751 mm, f/2

- lens: US12529871B2/table-1
- source: US12529871B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.751
- f_number: 2
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Optical imaging lens
and imaging device". It has 7 elements and 2 aspheric surfaces. The focal length is 4.751 mm at f/2,
with a half field of 56.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.993 | 1.001 | 1.88 / 39.2 | element 1 |
| 2 | 5.416 | 6.301 | air |  |
| 3 | -7.424 | 4.734 | 1.72 / 43.7 | element 2 |
| 4 | -11.175 | 0.084 | air |  |
| 5 | 19.938 | 2.406 | 1.9 / 31.3 | element 3 |
| 6 | -60.003 | 1.925 | air |  |
| 7 | infinity | 1.522 | air | stop in the patent, stop |
| 8 | 17.175 | 3.094 | 1.62 / 63.4 | 7 in the patent, element 4 |
| 9 | -72.239 | 0.101 | air | 8 in the patent |
| 10 | 10.031 | 2.468 | 1.59 / 68.5 | 9 in the patent, element 5 |
| 11 | -16.764 | 0.69 | 1.92 / 18.9 | 10 in the patent, element 6 |
| 12 | 10.443 | 1.398 | air | 11 in the patent |
| 13 | 12.017 | 2.761 | 1.81 / 40.9 | 12 in the patent, element 7, asphere |
| 14 | -42.544 | 0.692 | air | 13 in the patent, asphere |
| 15 | infinity | 1 | 1.52 / 64.2 | 14 in the patent |
| 16 | infinity | 4.822 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -6.78 | 3.859E-04 | -1.373E-05 | 1.089E-06 | -5.183E-08 | 9.481E-10 |
| 14 | 21.696 | 3.011E-04 | -6.031E-06 | 7.308E-07 | -3.363E-08 | 5.547E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.751 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.4 deg | 4.508 | mm | 0.0902 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
