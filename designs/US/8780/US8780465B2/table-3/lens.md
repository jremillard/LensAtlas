# Miniature camera lens, 5 elements, 3.94 mm

- lens: US8780465B2/table-3
- source: US8780465B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system for
camera". It has 5 elements and 10 aspheric surfaces. The focal length is 3.94 mm.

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
| 1 | 1.858 | 0.63 | 1.543 / 56.0 | element 1, asphere |
| 2 | 22.800 | 0.08 | air | asphere |
| 3 | 4.089 | 0.32 | 1.635 / 23.7 | element 2, asphere |
| 4 | 1.658 | 0.21 | air | asphere |
| 5 | 4.173 | 0.59 | 1.543 / 56.0 | element 3, asphere |
| 6 | -10.312 | 0.38 | air | asphere |
| 7 | -6.405 | 0.68 | 1.543 / 56.0 | element 4, asphere |
| 8 | -1.621 | 0.31 | air | asphere |
| 9 | 22.423 | 0.5 | 1.543 / 56.0 | element 5, asphere |
| 10 | 1.275 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 12 | infinity | 0.391113 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.4E-03 | -2.1E-03 | 1.09E-02 | 5.7E-03 | 0 |
| 2 | 0 | -4.56E-02 | 1.602E-01 | -9.94E-02 | 0 | 0 |
| 3 | 0 | -2.037E-01 | 3.035E-01 | -2.414E-01 | 0 | 0 |
| 4 | 0 | -2.033E-01 | 2.528E-01 | -1.822E-01 | 1.93E-02 | 0 |
| 5 | 0 | -5.38E-02 | 2.04E-02 | 1.21E-02 | 3.18E-02 | -2.24E-02 |
| 6 | 0 | -3.77E-02 | -1.047E-01 | 1.179E-01 | -1.157E-01 | 5.69E-02 |
| 7 | 0 | 2.72E-02 | -1.782E-01 | 2.284E-01 | -2.547E-01 | 1.598E-01 |
| 8 | -0.9827 | 3.72E-02 | -9.18E-02 | 1.788E-01 | -2.169E-01 | 1.592E-01 |
| 9 | 0 | -4.123E-01 | 2.687E-01 | -1.214E-01 | 3.83E-02 | -5.9E-03 |
| 10 | -7.416 | -1.583E-01 | 8.92E-02 | -3.53E-02 | 8.5E-03 | -1.2E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0255 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.69 for the last distance. There the rays do not meet: they come together 0.3911
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The text puts the aperture stop between lens 1 and lens 2 and gives no distance. Here it is the
  rear surface of lens 1.
- Unclear: rays far from the axis do not meet. The text names aspheric terms A to F but the table
  ends with E, and the terms have only four decimals.
