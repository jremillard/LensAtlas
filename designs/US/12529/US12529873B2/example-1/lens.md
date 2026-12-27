# Camera lens, 21 elements, 71.501 mm, f/2.88

- lens: US12529873B2/example-1
- source: US12529873B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.501
- f_number: 2.88
- half_field_deg: 16.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical device, and method
for manufacturing zoom optical system". It has 21 elements and 2 aspheric surfaces. The focal length
is 71.501 mm at f/2.88, with a half field of 16.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.895 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.34563 | 2.8 | 2.001 / 29.12 | element 1 |
| 2 | 85.133 | 9.7 | 1.49782 / 82.57 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 92.01324 | 7.7 | 1.43385 / 95.25 | element 3 |
| 5 | 696.98757 | 1.59716 | air |  |
| 6 | 58.77 | 1.9 | 1.603 / 65.44 | element 4 |
| 7 | 31.87745 | 10.3 | air |  |
| 8 | -186.53352 | 1.6 | 1.49782 / 82.57 | element 5 |
| 9 | 105.34866 | 0.8 | air |  |
| 10 | 41.08366 | 3.7 | 1.66382 / 27.35 | element 6 |
| 11 | 64.00891 | 5.5 | air |  |
| 12 | -71.62319 | 1.9 | 1.49782 / 82.57 | element 7 |
| 13 | 88.67881 | 37.80333 | air |  |
| 14 | 69.46271 | 3.2 | 1.94595 / 17.98 | element 8 |
| 15 | 201.8299 | 14.09965 | air |  |
| 16 | 126.26563 | 4.7 | 1.49782 / 82.57 | element 9 |
| 17 | -126.26563 | 0.1 | air |  |
| 18 | 47.66354 | 3.85 | 1.49782 / 82.57 | element 10 |
| 19 | 122.86616 | 4.24982 | air |  |
| 20 | infinity | 3.5 | air | stop |
| 21 | -84.82141 | 1.8 | 1.92286 / 20.88 | element 11 |
| 22 | 52.171 | 5 | 1.49782 / 82.57 | element 12 |
| 23 | -170.93248 | 5.35666 | air |  |
| 24 | 111.64091 | 1.7 | 1.85026 / 32.35 | element 13 |
| 25 | 60.55636 | 2 | air |  |
| 26 | 58.68256 | 7.7 | 1.59306 / 66.97 | element 14, asphere |
| 27 | -55.839 | 1.7 | 1.62004 / 36.4 | element 15 |
| 28 | -95.85894 | 1.3 | air |  |
| 29 | 58.0393 | 2.7 | 1.801 / 34.92 | element 16 |
| 30 | 135.30037 | 3.81632 | air |  |
| 31 | -369.28597 | 2 | 1.94595 / 17.98 | element 17 |
| 32 | -98.65201 | 0.8 | air |  |
| 33 | 1344.92022 | 1.25 | 1.713 / 53.96 | element 18 |
| 34 | 37.13115 | 28.12371 | air |  |
| 35 | 119.39985 | 3.85 | 1.90265 / 35.77 | element 19 |
| 36 | -119.39985 | 3.7896 | air |  |
| 37 | -83.23047 | 1.9 | 1.51696 / 64.14 | element 20, asphere |
| 38 | -335.27926 | 4.1 | air |  |
| 39 | -54.71091 | 1.9 | 1.56384 / 60.71 | element 21 |
| 40 | -276.64763 | 32.546997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 0 | -2E-06 | 8.31E-10 | -6.83E-12 | 2.63E-14 | -3.55E-17 |
| 37 | 0 | 1.18E-06 | 1.63E-09 | -7.32E-12 | 2.41E-14 | -2.65E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.50119 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.5469 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
