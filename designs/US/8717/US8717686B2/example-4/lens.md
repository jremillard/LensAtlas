# Camera lens, 11 elements, 31 mm, f/1.84

- lens: US8717686B2/example-4
- source: US8717686B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31
- f_number: 1.84
- half_field_deg: 35.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and optical
system manufacturing method". It has 11 elements and 2 aspheric surfaces. The focal length is 31 mm
at f/1.84, with a half field of 35.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.8755 | 1.5 | 1.7725 / 49.61 | element 1 |
| 2 | 24.347 | 6.4422 | air |  |
| 3 | 46.88 | 1.5 | 1.7725 / 49.61 | element 2 |
| 4 | 30 | 0.1 | 1.5205 / 50.97 | element 3 |
| 5 | 28.1565 | 10 | air | asphere |
| 6 | 39.4043 | 6 | 1.83481 / 42.76 | element 4 |
| 7 | 799.7751 | 1.3 | 1.51823 / 58.82 | element 5 |
| 8 | 50.6325 | 11.3148 | air |  |
| 9 | 34.7711 | 5.7076 | 1.804 / 46.58 | element 6 |
| 10 | -127.3217 | 4.2607 | air |  |
| 11 | infinity | 1.8217 | air | stop |
| 12 | 311.4924 | 1.2 | 1.58144 / 40.98 | element 7 |
| 13 | 50.7052 | 5 | air |  |
| 14 | -23.2205 | 1.4 | 1.78472 / 25.64 | element 8 |
| 15 | 45.6877 | 4 | 1.59319 / 67.9 | element 9 |
| 16 | -102.0531 | 0.5 | air |  |
| 17 | 224.5463 | 3.3243 | 1.7725 / 49.62 | element 10 |
| 18 | -72.9478 | 1.1 | air | asphere |
| 19 | -271.1411 | 4.5 | 1.804 / 46.6 | element 11 |
| 20 | -28.5408 | 40.081081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.78292E-06 | -3.64587E-09 | -1.01198E-11 | 3.37967E-15 |
| 18 | 0 | 1.43983E-05 | 6.14666E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 40.08 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.45 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
