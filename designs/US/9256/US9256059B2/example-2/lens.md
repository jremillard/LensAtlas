# Camera lens, 18 elements, 18.5 mm, f/3.6

- lens: US9256059B2/example-2
- source: US9256059B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.6
- half_field_deg: 30.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital appliance". It has 18 elements and 4 aspheric surfaces. The focal length is 18.5 mm at
f/3.6, with a half field of 30.27 degrees.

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
- Half field: 30.275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.894 | 2.3 | 1.72916 / 54.67 | element 1 |
| 2 | 23.175 | 5.62 | air |  |
| 3 | 44.129 | 0.08 | 1.514 / 53 | element 2, asphere |
| 4 | 31.909 | 1.8 | 1.72916 / 54.67 | element 3 |
| 5 | 19.27 | 7.64 | air |  |
| 6 | 189.96 | 1.7 | 1.8042 / 46.5 | element 4 |
| 7 | 28.692 | 0.08 | 1.514 / 53 | element 5 |
| 8 | 23.892 | 6.86 | air | asphere |
| 9 | 40.196 | 5.43 | 1.68893 / 31.16 | element 6 |
| 10 | -202.837 | 26.95 | air |  |
| 11 | 36.049 | 2 | 1.80518 / 25.46 | element 7 |
| 12 | 21.79 | 0.01 | 1.514 / 42.8 | element 8 |
| 13 | 21.79 | 5.06 | 1.64769 / 33.84 | element 9 |
| 14 | 148.319 | 6.42 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 21.2 | 7.43 | 1.497 / 81.61 | element 10 |
| 17 | -27.461 | 0.01 | 1.514 / 42.8 | element 11 |
| 18 | -27.461 | 1.12 | 1.72916 / 54.67 | element 12 |
| 19 | -246.857 | 2.33 | air |  |
| 20 | 27.538 | 1 | 1.8042 / 46.5 | element 13 |
| 21 | 11.317 | 0.01 | 1.514 / 42.8 | element 14 |
| 22 | 11.317 | 7.15 | 1.497 / 81.61 | element 15 |
| 23 | -23.878 | 0.01 | 1.514 / 42.8 | element 16 |
| 24 | -23.878 | 1 | 1.72916 / 54.67 | element 17 |
| 25 | 51.442 | 1.34 | air |  |
| 26 | 1000.213 | 3.95 | 1.58313 / 59.39 | element 18, asphere |
| 27 | -28.052 | 37.7 | air | asphere |
| 28 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.732 | 1.552E-05 | -7.975E-09 | 1.063E-11 | 7.872E-15 | -2.952E-17 | -9.759E-21 |
| 8 | -3.902 | 2.96E-05 | -1.061E-07 | 1.524E-10 | -2.983E-13 | 1.792E-17 | -9.759E-21 |
| 26 | 0 | 2.037E-05 | 3.707E-07 | -1.487E-09 | 2.256E-11 | 0 | 0 |
| 27 | -14.275 | -5.95E-05 | 8.978E-07 | -5.962E-09 | 3.899E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
