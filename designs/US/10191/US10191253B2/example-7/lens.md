# Camera lens, 13 elements, 25.77 mm, f/1.29

- lens: US10191253B2/example-7
- source: US10191253B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.77
- f_number: 1.29
- half_field_deg: 24.43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 13 elements and 2 aspheric surfaces. The focal length is 25.77 mm
at f/1.29, with a half field of 24.43 degrees.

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
- Half field: 24.435 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 848.636 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 26.057 | 1.34 | air |  |
| 3 | 30.008 | 4.14 | 2.001 / 29.13 | element 2 |
| 4 | 79.152 | 0.4 | air |  |
| 5 | 31.332 | 3.61 | 2.00069 / 25.46 | element 3 |
| 6 | 72.289 | 1.5 | 1.58144 / 40.75 | element 4 |
| 7 | 14.571 | 10.23 | air |  |
| 8 | -26.712 | 1.5 | 1.85478 / 24.8 | element 5 |
| 9 | 34.227 | 8.21 | 1.6968 / 55.53 | element 6 |
| 10 | -37.482 | 0.2 | air |  |
| 11 | 52.231 | 5.56 | 1.6968 / 55.53 | element 7 |
| 12 | -44.033 | 0.2 | air |  |
| 13 | 30.054 | 3.96 | 1.43875 / 94.93 | element 8 |
| 14 | 169.005 | 1.03 | air |  |
| 15 | infinity | 2.9 | air | stop |
| 16 | 1643.12 | 1.2 | 1.7432 / 49.34 | element 9, asphere |
| 17 | 24.933 | 9.15 | air | asphere |
| 18 | -933.181 | 3.97 | 1.72916 / 54.68 | element 10 |
| 19 | -31.002 | 0.2 | air |  |
| 20 | 22.554 | 5.95 | 2.001 / 29.13 | element 11 |
| 21 | -178.529 | 1.2 | 1.85478 / 24.8 | element 12 |
| 22 | 17.042 | 2.82 | air |  |
| 23 | 59.139 | 2.97 | 1.72916 / 54.68 | element 13 |
| 24 | -698.477 | 11.56 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -1.06473E-05 | 2.88989E-08 | -8.90399E-12 |
| 17 | 0 | -2.82395E-06 | 9.74767E-09 | 1.85663E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.77 | mm | 0.103 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.435 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
