# Camera lens, 13 elements, 10 mm, f/2.5

- lens: US9541743B2/example-8
- source: US9541743B2
- example: Example 8, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 13 elements and one aspheric surface. The focal length is 10 mm at f/2.5,
with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.8679 | 0.872 | 1.67003 / 47.23 | element 1 |
| 2 | 12.8384 | 0.073 | 1.52771 / 41.86 | element 2 |
| 3 | 11.2617 | 5.209 | air | asphere |
| 4 | -46.1298 | 0.751 | 1.497 / 81.54 | element 3 |
| 5 | 24.909 | 10.522 | air |  |
| 6 | 30.7719 | 0.78 | 1.74077 / 27.79 | element 4 |
| 7 | 12.3571 | 6.351 | 1.738 / 32.26 | element 5 |
| 8 | -62.9591 | 19.225 | air |  |
| 9 | 30.4509 | 2.257 | 1.51742 / 52.43 | element 6 |
| 10 | -69.9484 | 1.37 | air |  |
| 11 | -22.3193 | 0.509 | 1.72916 / 54.68 | element 7 |
| 12 | 4825.4325 | 1.453 | air |  |
| 13 | infinity | 9.613 | air | stop |
| 14 | 156.9934 | 0.587 | 1.804 / 46.58 | element 8 |
| 15 | 12.6311 | 4.398 | 1.497 / 81.54 | element 9 |
| 16 | -10.848 | 0.222 | air |  |
| 17 | -9.8962 | 1.217 | 1.804 / 46.58 | element 10 |
| 18 | 104.4568 | 5.189 | 1.497 / 81.54 | element 11 |
| 19 | -17.422 | 0.096 | air |  |
| 20 | 138.561 | 4.469 | 1.497 / 81.54 | element 12 |
| 21 | -16.4603 | 0.228 | air |  |
| 22 | 51.654 | 2.155 | 1.67003 / 47.23 | element 13 |
| 23 | -152.6019 | 8.77 | air |  |
| 24 | infinity | 33.914 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.453 | 1.50847 / 61.19 |  |
| 26 | infinity | 0.003649 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.7776168E-06 | -5.7833183E-05 | -4.9497647E-06 | 2.0585791E-06 | -2.197898E-07 | -1.3484847E-07 | 4.9158816E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -7.3692226E-09 | 6.1627499E-10 | -4.8390077E-11 | 5.2879972E-12 | -3.943968E-13 | 1.1068858E-14 | 2.1443745E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
