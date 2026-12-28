# Camera lens, 18 elements, 18.5 mm, f/3.6

- lens: US9256059B2/example-3
- source: US9256059B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | 56.7 | 2.29 | 1.72916 / 54.67 | element 1 |
| 2 | 22.554 | 5.87 | air |  |
| 3 | 41.654 | 0.08 | 1.514 / 53 | element 2, asphere |
| 4 | 31.079 | 1.8 | 1.72916 / 54.67 | element 3 |
| 5 | 20.06 | 7.48 | air |  |
| 6 | 185.198 | 2.8 | 1.8042 / 46.5 | element 4 |
| 7 | 27.947 | 0.08 | 1.514 / 53 | element 5 |
| 8 | 23.102 | 7.04 | air | asphere |
| 9 | 40.53 | 5.29 | 1.68893 / 31.16 | element 6 |
| 10 | -214.872 | 26.65 | air |  |
| 11 | 36.851 | 1.03 | 1.80518 / 25.46 | element 7 |
| 12 | 24.227 | 0.01 | 1.514 / 42.8 | element 8 |
| 13 | 24.227 | 4.83 | 1.64769 / 33.84 | element 9 |
| 14 | 252.802 | 6.02 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 21.433 | 7.21 | 1.497 / 81.61 | element 10 |
| 17 | -28.12 | 0.01 | 1.514 / 42.8 | element 11 |
| 18 | -28.12 | 1.4 | 1.72916 / 54.67 | element 12 |
| 19 | -363.927 | 1 | air |  |
| 20 | 30.96 | 1.55 | 1.83481 / 42.71 | element 13 |
| 21 | 12.048 | 0.01 | 1.514 / 42.8 | element 14 |
| 22 | 12.048 | 7.17 | 1.497 / 81.61 | element 15 |
| 23 | -19.165 | 0.01 | 1.514 / 42.8 | element 16 |
| 24 | -19.165 | 2 | 1.67293 / 55.04 | element 17 |
| 25 | 46.395 | 1.41 | air |  |
| 26 | 1001.959 | 4.06 | 1.58313 / 59.39 | element 18, asphere |
| 27 | -26.005 | 37.7 | air | asphere |
| 28 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 2.575 | 9.77E-06 | -7.84E-09 | 9.28E-12 | -4.014E-14 | -2.952E-17 | -9.759E-21 |
| 8 | -5.577 | 4.396E-05 | -1.562E-07 | 2.102E-10 | -2.057E-13 | 1.792E-17 | -9.759E-21 |
| 26 | 0 | 1.808E-05 | 3.577E-07 | -8.15E-10 | 2.178E-11 | 0 | 0 |
| 27 | -13.787 | -7.676E-05 | 1.055E-06 | -7.11E-09 | 5.003E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
