# Camera lens, 18 elements, 18.5 mm, f/3.6

- lens: US9256059B2/example-4
- source: US9256059B2
- example: Example 4, TABLE-US-00004 in text.md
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
| 1 | 54.832 | 2.3 | 1.72916 / 54.67 | element 1 |
| 2 | 22.758 | 5.71 | air |  |
| 3 | 41.464 | 0.08 | 1.514 / 53 | element 2, asphere |
| 4 | 31 | 1.9 | 1.72916 / 54.67 | element 3 |
| 5 | 19.022 | 7.8 | air |  |
| 6 | 217.416 | 1.89 | 1.8042 / 46.5 | element 4 |
| 7 | 29.74 | 0.08 | 1.514 / 53 | element 5 |
| 8 | 24.392 | 7.15 | air | asphere |
| 9 | 42.198 | 5.19 | 1.68893 / 31.16 | element 6 |
| 10 | -191.291 | 26.89 | air |  |
| 11 | 43.386 | 2 | 1.80518 / 25.46 | element 7 |
| 12 | 25.144 | 0.01 | 1.514 / 42.8 | element 8 |
| 13 | 25.144 | 3.83 | 1.64769 / 33.84 | element 9 |
| 14 | -1413.103 | 6.06 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 20.205 | 6.61 | 1.497 / 81.61 | element 10 |
| 17 | -31.13 | 0.01 | 1.514 / 42.8 | element 11 |
| 18 | -31.13 | 2.5 | 1.72916 / 54.67 | element 12 |
| 19 | -147.824 | 1 | air |  |
| 20 | 41.294 | 1.37 | 1.7725 / 49.62 | element 13 |
| 21 | 11.607 | 0.01 | 1.514 / 42.8 | element 14 |
| 22 | 11.607 | 7.37 | 1.497 / 81.61 | element 15 |
| 23 | -18.185 | 0.01 | 1.514 / 42.8 | element 16 |
| 24 | -18.185 | 2 | 1.7725 / 49.62 | element 17 |
| 25 | 60.429 | 1.24 | air |  |
| 26 | 999.957 | 4.24 | 1.58313 / 59.39 | element 18, asphere |
| 27 | -23.539 | 37.7 | air | asphere |
| 28 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 2.501 | 9.645E-06 | -4.182E-09 | -8.855E-12 | -1.018E-14 | -2.952E-17 | -9.759E-21 |
| 8 | -5.646 | 3.812E-05 | -1.391E-07 | 1.895E-10 | -2.501E-13 | 1.792E-17 | -9.759E-21 |
| 26 | 0 | 2.251E-05 | 1.967E-07 | 1.352E-09 | 1.091E-11 | 0 | 0 |
| 27 | -12.375 | -9.225E-05 | 1.138E-06 | -7.236E-09 | 5.015E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
