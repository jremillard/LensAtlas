# Camera lens, 13 elements, 16.49 mm, f/1.47

- lens: US10018811B2/example-4
- source: US10018811B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.49
- f_number: 1.47
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 16.49 mm at f/1.47, with a half field of
41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.563 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 18.9136 | 5.5606 | air |  |
| 3 | 636.6799 | 1.6 | 1.58313 / 59.46 | element 2, asphere |
| 4 | 33.2533 | 8.8632 | air | asphere |
| 5 | -38.3424 | 1.3991 | 1.48749 / 70.24 | element 3 |
| 6 | 36.8284 | 1.8772 | air |  |
| 7 | 89.7884 | 5.308 | 2.001 / 29.13 | element 4 |
| 8 | -48.8233 | 1.187 | 1.58144 / 40.75 | element 5 |
| 9 | -95.3867 | 0.1471 | air |  |
| 10 | 28.0762 | 4.6541 | 1.90043 / 37.37 | element 6 |
| 11 | 107.3058 | 5.5739 | air |  |
| 12 | 18.4955 | 3.9203 | 1.83481 / 42.72 | element 7 |
| 13 | 83.8974 | 0.1437 | air |  |
| 14 | 30.5444 | 1.3318 | 1.95906 / 17.47 | element 8 |
| 15 | 13.2618 | 4.1127 | air |  |
| 16 | infinity | 3.9025 | air | stop |
| 17 | -12.2986 | 1.199 | 1.80357 / 40.31 | element 9, asphere |
| 18 | -12.8588 | 1.5878 | air | asphere |
| 19 | -32.4338 | 5.406 | 1.59282 / 68.62 | element 10 |
| 20 | -9.0368 | 1.1979 | 1.7495 / 35.33 | element 11 |
| 21 | -15.5948 | 0.1459 | air |  |
| 22 | -132.9824 | 5.4999 | 1.497 / 81.61 | element 12 |
| 23 | -16.207 | 1 | air |  |
| 24 | 132.1255 | 1.3 | 1.58144 / 40.75 | element 13 |
| 25 | 55.4049 | 13.9563 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.8264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.7185324E-04 | 8.5088313E-05 | 2.7584154E-05 | -3.0535569E-06 | -4.6577588E-07 | 7.6790964E-08 | 8.5063897E-10 |
| 4 | -1 | -9.2987188E-06 | 2.7497355E-04 | -6.286118E-05 | 1.8578344E-05 | -2.1403895E-06 | -2.0310628E-07 | 6.6603996E-08 |
| 17 | -1 | 1.7644116E-04 | -4.4650933E-04 | 4.7488815E-04 | -2.8001088E-04 | 9.440915E-05 | -1.2826113E-05 | -2.5461233E-06 |
| 18 | -1 | -1.6114309E-05 | 2.1627984E-04 | -1.522956E-04 | 5.5235436E-05 | 1.5864776E-05 | -1.7259108E-05 | 4.2461759E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -6.9684324E-10 | 2.4155061E-11 | 2.7529595E-12 | -1.8939529E-13 | -3.5875975E-15 | 5.6369879E-16 | -4.9327844E-18 |
| 4 | -2.9795022E-09 | -5.4237572E-10 | 6.0538096E-11 | 5.8451574E-13 | -3.6116882E-13 | 1.1562052E-14 | 8.4292125E-16 |
| 17 | 1.4687057E-06 | -2.2899707E-07 | -1.0780913E-08 | 9.0512702E-09 | -1.0268164E-09 | -5.8888055E-11 | 2.2584803E-11 |
| 18 | 2.241559E-07 | -2.831673E-07 | 3.6545621E-08 | 4.2072446E-09 | -1.3627436E-09 | 4.6619849E-11 | 1.6165451E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -7.0093132E-19 | 1.5218109E-20 | 2.367447E-22 | -6.5030093E-24 |
| 4 | -5.6240946E-17 | -8.2243948E-20 | 7.603774E-20 | -1.5367675E-21 |
| 17 | -1.3357666E-12 | -9.3391445E-14 | 1.4187129E-14 | -4.7644555E-16 |
| 18 | -1.6383709E-12 | -2.7804914E-14 | 1.0262065E-14 | -3.8279209E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.49 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
