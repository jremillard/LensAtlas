# Camera lens, 18 elements, 18.5 mm, f/3.6

- lens: US9256059B2/example-1
- source: US9256059B2
- example: Example 1, TABLE-US-00001 in text.md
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
- Half field: 30.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.466 | 2.3 | 1.72916 / 54.67 | element 1 |
| 2 | 22.882 | 5.75 | air |  |
| 3 | 42.477 | 0.08 | 1.514 / 53 | element 2, asphere |
| 4 | 31.616 | 1.8 | 1.72916 / 54.67 | element 3 |
| 5 | 19.407 | 7.62 | air |  |
| 6 | 201.373 | 1.73 | 1.8042 / 46.5 | element 4 |
| 7 | 27.873 | 0.08 | 1.514 / 53 | element 5 |
| 8 | 23.059 | 6.63 | air | asphere |
| 9 | 39.97 | 5.45 | 1.68893 / 31.16 | element 6 |
| 10 | -175.401 | 26.97 | air |  |
| 11 | 49.393 | 2 | 1.80518 / 25.46 | element 7 |
| 12 | 25.904 | 0.01 | 1.514 / 42.8 | element 8 |
| 13 | 25.904 | 4.84 | 1.64769 / 33.84 | element 9 |
| 14 | -302.784 | 6.15 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 18.791 | 8.37 | 1.497 / 81.61 | element 10 |
| 17 | -46.108 | 0.01 | 1.514 / 42.8 | element 11 |
| 18 | -46.108 | 1 | 1.72916 / 54.67 | element 12 |
| 19 | 1198.193 | 1 | air |  |
| 20 | 38.088 | 1 | 1.8042 / 46.5 | element 13 |
| 21 | 11.617 | 0.01 | 1.514 / 42.8 | element 14 |
| 22 | 11.617 | 7.85 | 1.497 / 81.61 | element 15 |
| 23 | -13.915 | 0.01 | 1.514 / 42.8 | element 16 |
| 24 | -13.915 | 1 | 1.72916 / 54.67 | element 17 |
| 25 | 63.311 | 1.21 | air |  |
| 26 | 999.995 | 4.41 | 1.58313 / 59.39 | element 18, asphere |
| 27 | -21.943 | 37.7 | air | asphere |
| 28 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.487 | 1.168E-05 | -4.148E-09 | 1.101E-12 | 1.894E-14 | -2.952E-17 | -9.759E-21 |
| 8 | -4.715 | 3.7E-05 | -1.31E-07 | 2.082E-10 | -3.243E-13 | 1.792E-17 | -9.759E-21 |
| 26 | 0 | 2.136E-05 | 1.939E-07 | 1.663E-09 | 1.02E-11 | 0 | 0 |
| 27 | -10.003 | -9.654E-05 | 1.095E-06 | -7.277E-09 | 5.471E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
