# Camera lens, 4 elements, 3.38 mm, f/1.98

- lens: US10983308B2/example-3
- source: US10983308B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 1.98
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 4 elements and 3 aspheric surfaces. The focal length is 3.38 mm at
f/1.98, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7532 | 1 | 1.72916 / 54.7 | element 1 |
| 2 | 2.8259 | 5.19 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 4.1573 | 3.4 | 1.55332 / 71.7 | element 2, asphere |
| 5 | -8.8716 | 0.1 | air | asphere |
| 6 | 4.7063 | 2.8 | 1.59282 / 68.7 | element 3 |
| 7 | -4.7063 | 0.84 | 1.82115 / 24.1 | element 4 |
| 8 | 11.142 | 2.8139 | air | asphere |
| 9 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 10 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.0210398 | -2.06343E-04 | 5.80482E-05 | 2.39433E-05 | -2.20384E-06 | -6.299E-08 | -6.74156E-09 |
| 5 | -9.37857 | 7.31715E-04 | 3.84169E-04 | -7.88239E-05 | 2.24097E-05 | 7.31955E-07 | -3.22748E-07 |
| 8 | -123.853 | 1.93153E-02 | -5.37485E-03 | 1.77277E-03 | -3.09542E-04 | 2.22329E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.5 deg | 2.234 | mm | 0.0447 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
