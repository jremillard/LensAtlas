# Miniature camera lens, 4 elements, 3.24 mm, f/2.41

- lens: US8730594B2/table-6
- source: US8730594B2
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.41
- half_field_deg: 35.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 3.24 mm at
f/2.41, with a half field of 35.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6995 | 0.723 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | -5.8708 | 0.116 | air | asphere |
| 3 | -4.4436 | 0.379 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 8.2306 | 0.45 | air | asphere |
| 5 | -2.1959 | 0.559 | 1.5441 / 56 | element 3, asphere |
| 6 | -0.6198 | 0.03 | air | asphere |
| 7 | -100 | 0.483 | 1.5346 / 56.2 | element 4, asphere |
| 8 | 0.7354 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.413256582 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.791 | 2.221E-02 | -1.026E-01 | 1.933E-01 | -4.347E-01 | 0 | 0 | 0 |
| 2 | 0 | -2.926E-01 | -1.544E-01 | 3.067E-01 | -2.089E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.325E-01 | -1.554E-01 | 5.505E-01 | -1.37E-01 | 0 | 0 | 0 |
| 4 | -29.55 | -6.048E-02 | -9.395E-04 | 9.007E-02 | -1.423E-01 | 8.051E-02 | 0 | 0 |
| 5 | 0.71 | 6.936E-02 | -4.231E-01 | 2.236E+00 | -6.091E+00 | 8.765E+00 | -6.571E+00 | 1.974E+00 |
| 6 | -3.837 | -3.15E-01 | 5.549E-01 | -5.49E-01 | 3.037E-01 | -6.809E-03 | -6.093E-02 | 2.144E-02 |
| 7 | 0 | -7.214E-02 | 3.64E-03 | 5.307E-03 | 0 | 0 | 0 | 0 |
| 8 | -7.114 | -1.468E-01 | 1.121E-01 | -7.492E-02 | 3.249E-02 | -8.854E-03 | 1.352E-03 | -8.878E-05 |
| 10 | 0.3067 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
