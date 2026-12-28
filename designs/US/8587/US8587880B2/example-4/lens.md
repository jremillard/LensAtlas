# Camera lens, 8 elements, 23.12 mm, f/2.05

- lens: US8587880B2/example-4
- source: US8587880B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.12
- f_number: 2.05
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Small-size wide angle lens and camera
including the lens". It has 8 elements and 2 aspheric surfaces. The focal length is 23.12 mm at
f/2.05, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.67 | 0.91 | 1.84666 / 23.8 | element 1 |
| 2 | 8.82 | 2.51 | 1.883 / 40.8 | element 2 |
| 3 | 21.86 | 0.9 | air |  |
| 4 | infinity | 2.45 | air | stop |
| 5 | -21.2 | 1.7 | 1.83481 / 42.7 | element 3 |
| 6 | -11.63 | 0.22 | air |  |
| 7 | -10.08 | 0.91 | 1.5927 / 35.3 | element 4 |
| 8 | 10.9 | 5.52 | 1.883 / 40.8 | element 5 |
| 9 | -15.91 | 0.5 | air |  |
| 10 | 58.91 | 2.5 | 1.6935 / 53.2 | element 6, asphere |
| 11 | 12.62 | 4.36 | air | asphere |
| 12 | -12.5 | 1.1 | 1.92286 / 18.9 | element 7 |
| 13 | -22.72 | 0.2 | air |  |
| 14 | 71.98 | 4.09 | 1.883 / 40.8 | element 8 |
| 15 | -46.8 | 2.8 | air |  |
| 16 | infinity | 2.33 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.713224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | -5.7845399E-04 | -3.1114502E-04 | -1.3052687E-04 | 2.4222186E-05 | -1.5361505E-06 | -6.3113952E-08 | 1.4739312E-09 |
| 11 | -1 | -1.5775636E-03 | 1.4693119E-03 | -1.5715255E-03 | 6.9870641E-04 | -1.7543789E-04 | 2.2915458E-05 | -1.2505665E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 9.4475152E-10 | 1.3608174E-10 | 7.1522887E-12 | -1.1244077E-12 | -3.2802709E-13 | -4.805284E-14 | -4.1625587E-15 |
| 11 | 1.7587861E-07 | -6.3133824E-08 | 5.2081152E-09 | 6.6806378E-10 | -9.4587663E-11 | -3.2257234E-12 | 5.9830787E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -5.2638979E-17 | 9.2147146E-17 | 2.4137337E-17 | -9.5124792E-19 |
| 11 | 2.3276506E-14 | -1.1841488E-15 | -3.5027018E-16 | 1.8859958E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.12 | mm | 0.0925 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.03 | mm | 0.0201 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.7 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
