# Camera lens, 6 elements, 10.76 mm, f/2.8

- lens: US10746966B2/embodiment-2
- source: US10746966B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.76
- f_number: 2.8
- half_field_deg: 15.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging optical
system". It has 6 elements and 12 aspheric surfaces. The focal length is 10.76 mm at f/2.8, with a
half field of 15.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.862 | 0.877 | 1.544 / 56 | element 1, asphere |
| 2 | 5.731 | 0.3 | air | asphere |
| 3 | 9.934 | 1.486 | 1.535 / 57.1 | element 2, asphere |
| 4 | -8.194 | 0.109 | air | asphere |
| 5 | 252.117 | 0.46 | 1.661 / 20.4 | element 3, asphere |
| 6 | 5.433 | 0.52 | air | asphere |
| 7 | -7.429 | 0.45 | 1.661 / 20.4 | element 4, asphere |
| 8 | -25.284 | 0.15 | air | asphere |
| 9 | -15.87 | 1.026 | 1.661 / 20.4 | element 5, asphere |
| 10 | -4.402 | 1.05 | air | asphere |
| 11 | -2.582 | 0.501 | 1.544 / 56 | element 6, asphere |
| 12 | -6.305 | 0.589 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.032802 | -6.0442E-04 | -1.622E-04 | 7.0563E-07 | -1.3988E-06 | -1.1821E-06 | -2.5451E-07 | -2.405E-08 |
| 2 | 0 | 1.7436E-03 | 2.0774E-04 | -1.1192E-05 | 1.1117E-06 | 1.0541E-06 | -9.4854E-08 | -1.0299E-07 |
| 3 | 0 | -6.3866E-04 | 2.1473E-06 | 3.9475E-05 | 2.0144E-06 | -1.329E-06 | -1.2117E-07 | 4.9684E-09 |
| 4 | 0 | 1.2655E-04 | -5.2649E-04 | -7.7839E-05 | 7.745E-06 | 4.1673E-07 | -1.7105E-06 | 7.678E-08 |
| 5 | 0 | -6.527E-04 | 5.7888E-05 | -4.2231E-06 | -2.3871E-05 | -3.3749E-06 | 1.0454E-06 | 7.642E-08 |
| 6 | 0.98374 | 1.1195E-03 | -2.1981E-04 | 6.1431E-05 | 1.1294E-05 | -1.2755E-05 | -1.2174E-05 | -4.9601E-06 |
| 7 | 0 | -1.0145E-03 | -6.1916E-04 | -2.1262E-04 | -3.234E-05 | -7.6586E-06 | -1.1951E-05 | -1.0336E-05 |
| 8 | 0 | 1.1878E-03 | 5.9856E-04 | 2.3246E-04 | 3.6456E-05 | -6.3357E-06 | -3.9896E-06 | 9.9518E-07 |
| 9 | 0 | -1.4383E-03 | -2.5474E-04 | -8.3632E-05 | -1.9274E-05 | 3.8029E-07 | 2.6025E-06 | 9.093E-07 |
| 10 | -0.94988 | 1.5549E-03 | -3.3709E-05 | -1.7805E-04 | -4.5475E-05 | -7.1366E-06 | -3.3189E-07 | 1.5506E-06 |
| 11 | 0 | 3.5209E-03 | -9.9401E-05 | -1.0311E-04 | -4.343E-05 | -2.1247E-05 | -4.6754E-06 | 3.284E-06 |
| 12 | 0.11909 | -4.5733E-03 | -1.9416E-04 | -6.514E-05 | -1.9376E-05 | -2.6624E-07 | 8.1258E-07 | -1.8154E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.76 | mm | 0.043 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The printed aspheric formula has 1−K·c²h², but the lens is sharp only with the printed K used as
  the usual conic constant (K = 0 is a sphere).
