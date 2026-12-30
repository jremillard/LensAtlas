# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-8
- source: US7035023B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.5 mm at f/4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 4.48 | 1.3 | 1.6097 / 57.8 | element 1, asphere |
| 3 | -1.184 | 0.35 | air | asphere |
| 4 | -0.736 | 1 | 1.6932 / 33.7 | element 2, asphere |
| 5 | -4.513 | 0.51 | air | asphere |
| 6 | 1.9 | 1.45 | 1.49171 / 57.4 | element 3, asphere |
| 7 | 14.643 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 1.028327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.3365 | -9.14011E-02 | 8.39441E-02 | -5.3414E-01 | 5.09483E-01 |
| 3 | -4.5319 | -2.82355E-01 | 2.46895E-01 | -2.20146E-01 | 7.2141E-02 |
| 4 | -1.94437 | -8.00758E-02 | 1.89855E-01 | -1.88017E-01 | 8.22559E-02 |
| 5 | -3.39972 | 1.92261E-02 | 3.02203E-02 | -1.31812E-02 | 2.23192E-03 |
| 6 | -5.99275 | 4.83485E-03 | -3.20884E-04 | 5.19715E-05 | -2.65021E-06 |
| 7 | -45.8361 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
