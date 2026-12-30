# Camera lens, 6 elements, 2.954 mm, f/2.8

- lens: US7841785B2/example-6
- source: US7841785B2
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.954
- f_number: 2.8
- half_field_deg: 30.64
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 6 elements and 6 aspheric surfaces. The
focal length is 2.954 mm at f/2.8, with a half field of 30.64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.64 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.758 | 0.36 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.303 | 1.8408 / 40.83 | stop |
| 3 | infinity | 0.114 | 1.61 / 26 | element 2 |
| 4 | 2.606 | 0.281 | air | asphere |
| 5 | -1.751 | 0.095 | 1.61 / 26 | element 3, asphere |
| 6 | infinity | 0.36 | 1.8408 / 40.83 |  |
| 7 | infinity | 0.198 | 1.61 / 26 | element 4 |
| 8 | -33.387 | 0.11 | air | asphere |
| 9 | 7.682 | 0.11 | 1.5305 / 55.72 | element 5, asphere |
| 10 | infinity | 0.312 | 1.8408 / 40.83 |  |
| 11 | infinity | 0.51 | 1.5305 / 55.72 | element 6 |
| 12 | 5.749 | 0.528 | air | asphere |
| 13 | infinity | -0.002431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0152 | -8.73E-03 | 1.07E-01 | -1.83E-01 | 6.94E-01 | -2.14E+00 | 8.57E+00 | 0 |
| 4 | 27.2 | 3.43E-02 | -4.99E-01 | 1.14E+00 | -9.83E-01 | -1.15E+01 | -1.45E+01 | -2.16E+02 |
| 5 | 11.1 | -1.82E-01 | -1.14E+00 | 2.31E+00 | -1.22E+01 | 3.69E+00 | 2.58E+01 | -3.77E+00 |
| 8 | 0 | -7.36E-02 | -2.57E-02 | -1.62E-02 | -2.96E-02 | 0 | 0 | 0 |
| 9 | -544 | -1.09E-01 | -2.61E-03 | -8.62E-03 | -1.58E-02 | -1.89E-02 | -1.65E-02 | -1.02E-02 |
| 12 | -131 | -1.39E-01 | 2.93E-02 | -2.37E-02 | -1.76E-02 | 8.83E-03 | 5.73E-03 | -3.87E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 4 | 8.29E+02 | 0 |
| 5 | -1.62E+03 | -2.05E+03 |
| 8 | 0 | 0 |
| 9 | 6.72E-04 | 1.6E-02 |
| 12 | 5.37E-05 | 1.47E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.954 | mm | 0.0118 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
