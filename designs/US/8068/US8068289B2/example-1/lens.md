# Camera lens, 11 elements, 25 mm, f/1.46

- lens: US8068289B2/example-1
- source: US8068289B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.46
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 25 mm at f/1.46, with a
half field of 40.9 degrees.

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
- Half field: 40.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.476 | 2.8 | 1.6968 / 55.5 | element 1 |
| 2 | 34.237 | 7.2 | air |  |
| 3 | 231.2 | 2.3 | 1.6968 / 55.5 | element 2 |
| 4 | 36.544 | 5.48 | air |  |
| 5 | 152.788 | 5.38 | 1.79952 / 42.2 | element 3 |
| 6 | -73.268 | 2.87 | air |  |
| 7 | 52.697 | 3.5 | 1.84666 / 23.8 | element 4 |
| 8 | 125.863 | 1.7 | 1.43875 / 95 | element 5 |
| 9 | 25.66 | 7.1 | air |  |
| 10 | infinity | 7.48 | air |  |
| 11 | 55.654 | 7.3 | 1.804 / 46.6 | element 6 |
| 12 | -44.368 | 2 | air |  |
| 13 | -160.594 | 1.48 | 1.7552 / 27.5 | element 7 |
| 14 | 83.004 | 3.13 | air |  |
| 15 | infinity | 8.68 | air | stop |
| 16 | -17.472 | 1.5 | 1.84666 / 23.8 | element 8 |
| 17 | 42.214 | 6.75 | 1.603 / 65.4 | element 9 |
| 18 | -26.911 | 0.15 | air | asphere |
| 19 | -160.623 | 6 | 1.43875 / 95 | element 10, asphere |
| 20 | -24.626 | 0.15 | air |  |
| 21 | -273.831 | 7.25 | 1.73 / 26 | element 11 |
| 22 | -30.409 | 40.429413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 1.29928E-05 | 9.54236E-09 | -1.36553E-10 | 3.48384E-13 |
| 19 | 0 | 3.56049E-07 | -3.33936E-08 | 7.24902E-11 | -3.40933E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
