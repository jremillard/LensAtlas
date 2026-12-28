# Camera lens, 17 elements, 32.016 mm, f/1.03

- lens: US12287457B2/example-8
- source: US12287457B2
- example: Example 8, TABLE-US-00027 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.016
- f_number: 1.03
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
17 elements and 2 aspheric surfaces. The focal length is 32.016 mm at f/1.03, with a half field of
24.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 544.79643 | 4 | 1.77848 / 50.15 | element 1 |
| 2 | -329.40666 | 0 | air |  |
| 3 | 171.17685 | 2 | 1.5247 / 64.05 | element 2 |
| 4 | 31.15456 | 16.344 | air |  |
| 5 | -43.20911 | 1.85 | 1.49206 / 56.49 | element 3 |
| 6 | -153.78121 | 0.893 | air |  |
| 7 | 4223.27884 | 4.163 | 2.00001 / 19.81 | element 4 |
| 8 | -124.9986 | 2.748 | air |  |
| 9 | -62.76448 | 1.6 | 1.59266 / 38.73 | element 5 |
| 10 | 122.79445 | 0.555 | air |  |
| 11 | 95.27148 | 17.893 | 1.5927 / 61.44 | element 6 |
| 12 | -34.6104 | 2 | 1.95606 / 32.39 | element 7 |
| 13 | -55.01221 | 0.2 | air |  |
| 14 | 101.95591 | 8.459 | 1.62174 / 60.32 | element 8 |
| 15 | -122.34642 | 0.1 | air |  |
| 16 | 45.86119 | 5.63 | 1.71107 / 55.95 | element 9 |
| 17 | 110.69731 | 0.274 | air |  |
| 18 | 34.28901 | 9.205 | 1.88038 / 39.45 | element 10 |
| 19 | -1227.95231 | 1.01 | 1.73753 / 34.32 | element 11 |
| 20 | 37.98136 | 1.673 | air |  |
| 21 | 60.22716 | 1.3 | 1.75889 / 27.06 | element 12 |
| 22 | 20.35734 | 9.209 | air |  |
| 23 | infinity | 10.535 | air | stop |
| 24 | -22.51494 | 1.21 | 1.86188 / 21.91 | element 13 |
| 25 | -559.19731 | 3.5 | 1.9713 / 30.87 | element 14 |
| 26 | -32.32704 | 0.1 | air |  |
| 27 | 35.2555 | 6.765 | 1.93472 / 34.53 | element 15 |
| 28 | -54.2007 | 1.21 | 1.71521 / 29.24 | element 16 |
| 29 | 34.296 | 2 | air |  |
| 30 | 66.06044 | 4.316 | 1.8061 / 40.73 | element 17, asphere |
| 31 | -75.57744 | 11.01 | air | asphere |
| 32 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 33 | infinity | 1.31 | air |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 30 | 0 | -1.605909E-05 | 3.6764526E-07 | -1.0351646E-08 | 1.7978702E-10 | -1.9824971E-12 | 1.3831448E-14 | -5.9045734E-17 |
| 31 | 0 | -9.2742747E-06 | 5.3900196E-07 | -1.5930881E-08 | 2.848109E-10 | -3.1889224E-12 | 2.2459545E-14 | -9.6446385E-17 |

| surface | A18 | A20 |
|---|---|---|
| 30 | 1.4088259E-19 | -1.4383063E-22 |
| 31 | 2.3063523E-19 | -2.3514647E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.016 | mm | 0.128 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
