# Camera lens, 4 elements, 3.39 mm, f/1.99

- lens: US10983308B2/example-5
- source: US10983308B2
- example: Numerical Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 1.99
- half_field_deg: 36.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 4 elements and 2 aspheric surfaces. The focal length is 3.39 mm at
f/1.99, with a half field of 36.54 degrees.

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
- Half field: 36.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8076 | 1 | 1.63854 / 55.4 | element 1 |
| 2 | 2.7362 | 5.5 | air |  |
| 3 | infinity | 0.3 | air | stop |
| 4 | 3.6847 | 3.9 | 1.55332 / 71.7 | element 2, asphere |
| 5 | -6.1678 | 0.1 | air | asphere |
| 6 | 5.2259 | 2.05 | 1.59349 / 67 | element 3 |
| 7 | -4.3264 | 0.075 | air |  |
| 8 | -3.925 | 1.45 | 1.80518 / 25.5 | element 4 |
| 9 | 6.077 | 1.4804 | air |  |
| 10 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.136753 | -6.77628E-04 | 5.02571E-05 | 2.90234E-05 | -2.13743E-06 | -4.12303E-07 | -5.00323E-08 |
| 5 | -10.3937 | 8.20316E-04 | 4.21977E-04 | -3.73703E-05 | 3.04891E-05 | 7.47551E-07 | -6.98262E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.02 | mm | 0.00808 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.54 deg | 2.2324 | mm | 0.0446 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
