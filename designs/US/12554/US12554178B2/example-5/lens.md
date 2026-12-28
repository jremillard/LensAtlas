# Camera lens, 20 elements, 89.85 mm, f/3.5

- lens: US12554178B2/example-5
- source: US12554178B2
- example: Numerical Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.85
- f_number: 3.5
- half_field_deg: 13.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 20 elements and 6 aspheric surfaces. The focal length is 89.85 mm at f/3.5, with a
half field of 13.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.764 | 4.45 | 1.90061 / 37.4 | element 1 |
| 2 | 48.352 | 7.05 | 1.84667 / 23.8 | element 2 |
| 3 | 95.755 | 1.29 | air |  |
| 4 | 93.722 | 5.94 | 1.75815 / 51.7 | element 3 |
| 5 | -96.642 | 0.11 | air |  |
| 6 | 2265.562 | 4.85 | 1.49689 / 81.6 | element 4 |
| 7 | -49.411 | 0.08 | air |  |
| 8 | 119.258 | 1.9 | 1.56124 / 46.7 | element 5 |
| 9 | 40.472 | 2.17 | air |  |
| 10 | 100.441 | 1.92 | 1.87539 / 26.5 | element 6 |
| 11 | 43.591 | 5.96 | 1.62831 / 64 | element 7 |
| 12 | -140.854 | 0.2 | air |  |
| 13 | 44.123 | 4.85 | 1.81643 / 46.6 | element 8 |
| 14 | -5194.885 | 2.93 | air |  |
| 15 | infinity | 2.87 | air | stop |
| 16 | 565.913 | 1.85 | 1.66816 / 59.8 | element 9 |
| 17 | 32.802 | 4.08 | air |  |
| 18 | -93.004 | 1.96 | 1.69895 / 30.1 | element 10 |
| 19 | 42.701 | 7 | 1.92322 / 18.9 | element 11 |
| 20 | -128.791 | 16.88 | air |  |
| 21 | -81.578 | 4.45 | 1.85264 / 23.4 | element 12 |
| 22 | 73.624 | 1.93 | air |  |
| 23 | 75.367 | 5.31 | 1.58313 / 59.4 | element 13, asphere |
| 24 | -65.208 | 5.31 | air | asphere |
| 25 | 70.409 | 8.58 | 1.58313 / 59.4 | element 14, asphere |
| 26 | -45.942 | 1.97 | air | asphere |
| 27 | -43.449 | 1.91 | 1.58313 / 59.4 | element 15, asphere |
| 28 | 234.483 | 26.95 | air | asphere |
| 29 | 126.223 | 4.06 | 1.58682 / 40.8 | element 16 |
| 30 | -133.29 | 0.12 | air |  |
| 31 | 67.398 | 6.53 | 1.49674 / 81.6 | element 17 |
| 32 | -59.104 | 1.62 | 1.77332 / 26.5 | element 18 |
| 33 | -297.679 | 2.95 | air |  |
| 34 | -93.896 | 3.89 | 1.84664 / 23.8 | element 19 |
| 35 | -42.064 | 1.95 | 1.79584 / 48.3 | element 20 |
| 36 | 69.704 | 28.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 1.11099E-06 | -7.29024E-09 | 4.55355E-11 | -4.80346E-14 |
| 24 | 0 | -4.92123E-06 | -3.26667E-09 | 4.29777E-11 | -4.54461E-14 |
| 25 | 0 | 9.62743E-07 | 2.46457E-09 | -1.40208E-11 | 3.68058E-14 |
| 26 | 0 | 8.94948E-07 | 2.56214E-09 | -1.02963E-11 | 2.94297E-14 |
| 27 | 0 | -1.09391E-07 | 1.89244E-08 | -2.42908E-11 | -3.62793E-14 |
| 28 | 0 | 5.11595E-06 | 1.68284E-08 | -3.73237E-11 | 1.67514E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.85 | mm | 0.359 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 28.19 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.54 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
