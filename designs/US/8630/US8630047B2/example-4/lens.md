# Miniature camera lens, 3 elements, 2.85 mm, f/2.2

- lens: US8630047B2/example-4
- source: US8630047B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.2
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.85 mm at f/2.2, with a half field of 31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 1.006 | 0.468 | 1.5251 / 56 | element 1, asphere |
| 3 | 3.705 | 0.493 | air | asphere |
| 4 | -2.996 | 0.29 | 1.6142 / 26 | element 2, asphere |
| 5 | 42.855 | 0.301 | air | asphere |
| 6 | 1.491 | 0.798 | 1.5251 / 56 | element 3, asphere |
| 7 | 1.585 | 0.1 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.191E-02 | -2.284E-01 | 7.89E-01 | -1.164E+00 | 0 | 0 | 0 |
| 3 | 0 | 1.31E-02 | -3.523E-01 | 1.107E+00 | -2.755E+00 | 2.303E+00 | -2.768E+00 | 0 |
| 4 | 0 | -7.447E-01 | -2.7E-01 | 1.437E+01 | -7.679E+01 | 1.709E+02 | -1.35E+02 | -2.604E+01 |
| 5 | 0 | -1.217E+00 | 2.922E+00 | -3.628E+00 | -8.85E-01 | 9.65E+00 | -7.188E+00 | -4.541E-02 |
| 6 | -13.86 | -4.643E-01 | 1.032E-01 | -3.742E-02 | 3.7E-03 | 6.688E-03 | 1.137E-02 | 2.661E-02 |
| 7 | 0 | -3.548E-01 | 7.583E-02 | 1.624E-02 | -3.585E-02 | -1.212E-03 | 1.097E-02 | -3.207E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
