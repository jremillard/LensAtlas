# Camera lens, 16 elements, 1 mm, f/1.6

- lens: US9383560B2/example-5
- source: US9383560B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 35.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 16 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.6,
with a half field of 35.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.306 | 0.2491 | 1.491 / 57.58 | element 1, asphere |
| 2 | 3.7513 | 0.5951 | air | asphere |
| 3 | 3.8621 | 0.1401 | 1.618 / 63.33 | element 2 |
| 4 | 1.786 | 0.9724 | air |  |
| 5 | -3.5515 | 0.1193 | 1.72342 / 37.95 | element 3 |
| 6 | 3.6996 | 0.2984 | air |  |
| 7 | 10.3538 | 0.3024 | 1.64769 / 33.79 | element 4 |
| 8 | -17.0509 | 1.9305 | air |  |
| 9 | -26.8254 | 0.3461 | 1.7725 / 49.6 | element 5 |
| 10 | -4.8745 | 0.0326 | air |  |
| 11 | 4.0359 | 0.349 | 1.7725 / 49.6 | element 6 |
| 12 | 18.2417 | 0.5097 | air |  |
| 13 | 4.1521 | 0.4219 | 1.7859 / 44.2 | element 7 |
| 14 | -6.2349 | 0.1099 | 1.60342 / 38.03 | element 8 |
| 15 | 5.6822 | 0.7146 | air |  |
| 16 | -7.4562 | 0.105 | 1.58913 / 61.14 | element 9 |
| 17 | 3.7502 | 1.4314 | air |  |
| 18 | 3.4233 | 0.0609 | 1.80518 / 25.42 | element 10 |
| 19 | 2.2745 | 0.0811 | air |  |
| 20 | 6.0032 | 0.1887 | 1.7725 / 49.6 | element 11 |
| 21 | -4.1304 | 0.1058 | air |  |
| 22 | -1.703 | 0.0919 | 1.7552 / 27.51 | element 12 |
| 23 | 2.5889 | 0.3518 | 1.618 / 63.33 | element 13 |
| 24 | -2.662 | 0.3422 | air |  |
| 25 | 10.9709 | 0.252 | 1.497 / 81.54 | element 14 |
| 26 | -5.4696 | 0.0155 | air |  |
| 27 | 14.6659 | 0.2229 | 1.69895 / 30.13 | element 15 |
| 28 | -7.5116 | 0.0497 | air |  |
| 29 | 6.3763 | 0.3097 | 1.713 / 53.87 | element 16 |
| 30 | -5.2234 | 0.8277 | air |  |
| 31 | infinity | 1.5047 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.000147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.44291 | 5.88157E-03 | 3.68904E-04 | -8.38742E-04 | -1.95828E-04 | 3.92245E-05 | 1.13939E-05 | -1.41814E-06 |
| 2 | -2.79882 | 1.2346E-04 | -1.32558E-03 | -9.18466E-04 | -2.92573E-04 | 1.37372E-05 | 1.95271E-05 | 2.09915E-06 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 1 | -1.82288E-06 | -8.56606E-07 | -1.80468E-07 | 2.13628E-08 | 3.71653E-09 |
| 2 | 9.9961E-07 | -5.62218E-07 | -5.59049E-09 | 7.38582E-09 | -1.16527E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.25 deg | 0.7005 | mm | 0.014 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
