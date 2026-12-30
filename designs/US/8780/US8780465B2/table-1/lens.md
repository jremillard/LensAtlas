# Miniature camera lens, 5 elements, 4.05 mm

- lens: US8780465B2/table-1
- source: US8780465B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system for
camera". It has 5 elements and 10 aspheric surfaces. The focal length is 4.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.848 | 0.62 | 1.543 / 56.0 | element 1, asphere |
| 2 | 23.379 | 0.08 | air | asphere |
| 3 | 6.605 | 0.36 | 1.635 / 23.7 | element 2, asphere |
| 4 | 1.729 | 0.18 | air | asphere |
| 5 | 3.287 | 0.48 | 1.543 / 56.0 | element 3, asphere |
| 6 | -16.575 | 0.52 | air | asphere |
| 7 | -2.149 | 0.72 | 1.543 / 56.0 | element 4, asphere |
| 8 | -0.877 | 0.15 | air | asphere |
| 9 | 50.000 | 0.5 | 1.543 / 56.0 | element 5, asphere |
| 10 | 1.114 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 12 | infinity | 0.777567 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.4E-03 | -4.1E-03 | 1.54E-02 | -2.5E-03 | 0 |
| 2 | 0 | -1.91E-02 | 7.59E-02 | -4.45E-02 | 0 | 0 |
| 3 | 0 | -1.486E-01 | 2.118E-01 | -1.457E-01 | 0 | 0 |
| 4 | 0 | -2.033E-01 | 2.187E-01 | -1.079E-01 | -1.6E-03 | 0 |
| 5 | 0 | -9.14E-02 | 2.89E-02 | -6.1E-02 | 1.737E-01 | -9.57E-02 |
| 6 | 0 | -2.32E-02 | -5.7E-03 | -7.11E-02 | 1.253E-01 | -4.67E-02 |
| 7 | 0 | -9.83E-02 | -3.59E-02 | -5.34E-02 | 1.083E-01 | -1.21E-02 |
| 8 | -1 | 2.995E-01 | -5.557E-01 | 7.744E-01 | -7.865E-01 | 5.168E-01 |
| 9 | 0 | -9.41E-02 | -2.09E-02 | 5.23E-02 | -2.67E-02 | 5.8E-03 |
| 10 | -7.416 | -9.18E-02 | 3.64E-02 | -1.24E-02 | 2.9E-03 | -4E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.69 for the last distance. There the rays do not meet: they come together 0.7776
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The text puts the aperture stop between lens 1 and lens 2 and gives no distance. Here it is the
  rear surface of lens 1.
- Unclear: rays far from the axis do not meet. The text names aspheric terms A to F but the table
  ends with E, and the terms have only four decimals.
