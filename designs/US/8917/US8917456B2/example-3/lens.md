# Camera lens, 10 elements, 60 mm, f/2.48

- lens: US8917456B2/example-3
- source: US8917456B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- f_number: 2.48
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Medium telephoto lens and imaging device". It
has 10 elements and 2 aspheric surfaces. The focal length is 60 mm at f/2.48, with a half field of
12.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4397 | 3.5 | 1.48749 / 70.2 | element 1 |
| 2 | -318.15 | 0.1 | air |  |
| 3 | 29 | 4 | 1.58913 / 61.1 | element 2 |
| 4 | 53.9766 | 0.1 | air |  |
| 5 | 17.5 | 4.97 | 1.72916 / 54.7 | element 3 |
| 6 | 35.5069 | 1.01 | 1.6668 / 33.1 | element 4 |
| 7 | 12.771 | 4.2 | air |  |
| 8 | infinity | 2.6 | air | stop |
| 9 | -299.9981 | 1.01 | 1.59551 / 39.2 | element 5 |
| 10 | 17.3358 | 3 | 1.497 / 81.5 | element 6 |
| 11 | 28.4491 | 1.68 | air |  |
| 12 | 27.0007 | 2.8 | 1.80348 / 40.4 | element 7, asphere |
| 13 | 250.3329 | 1.5 | air | asphere |
| 14 | -437.9348 | 1 | 1.804 / 46.6 | element 8 |
| 15 | 24.5065 | 3 | air |  |
| 16 | 30.1064 | 2.42 | 1.48749 / 70.2 | element 9 |
| 17 | 58.08 | 2 | air |  |
| 18 | 95.5653 | 3.41 | 1.8061 / 40.9 | element 10 |
| 19 | -57.2401 | 20.41 | air |  |
| 20 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -23.71221 | -4.311992E-05 | 2.603302E-04 | -4.515822E-05 | 6.428805E-06 | -1.97251E-07 | -1.055141E-07 | 1.579749E-08 |
| 13 | -100.99996 | -7.853603E-06 | 6.591844E-05 | -1.694469E-05 | 2.651641E-06 | -2.262231E-07 | 4.87396E-08 | -8.18312E-09 |

| surface | A10 |
|---|---|
| 12 | -6.668258E-10 |
| 13 | 4.768882E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
