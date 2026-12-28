# Miniature camera lens, 3 elements, 1.5 mm, f/2.3

- lens: US8941930B2/example-3
- source: US8941930B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 2.3
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.5 mm at f/2.3, with a half field of
40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.949 | 0.395 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | -39.146 | 0.246 | air | asphere |
| 3 | -0.653 | 0.242 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -0.727 | 0.144 | air | asphere |
| 5 | 0.777 | 0.489 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.618 | 0.19 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.83 | 1.732E+00 | -9.682E+00 | 1.93E+01 | 6.887E+01 | -2.415E+02 | 0 | 0 |
| 2 | 0 | -3.94E-01 | 1.553E+00 | -4.154E+01 | 1.418E+02 | -1.844E+02 | 0 | 0 |
| 3 | -3.111 | -1.856E-01 | -3.083E+01 | 3.817E+02 | -2.283E+03 | 8.087E+03 | -1.621E+04 | 1.263E+04 |
| 4 | 0 | -1.871E+00 | 1.528E+01 | -6.316E+01 | 2.572E+02 | -3.233E+02 | -2.418E+02 | 2.873E+02 |
| 5 | -19.51 | -7.88E-01 | 2.417E+00 | -4.829E+00 | 5.373E+00 | -1.829E+00 | -9.789E-01 | 0 |
| 6 | -5.455 | -5.256E-01 | 9.534E-01 | -1.069E+00 | 2.983E-01 | 4.627E-01 | -3.888E-01 | 7.672E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
