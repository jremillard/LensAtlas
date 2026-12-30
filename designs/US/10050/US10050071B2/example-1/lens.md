# Miniature camera lens, 6 elements, 0.84 mm, f/4

- lens: US10050071B2/example-1
- source: US10050071B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.84
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY SEMICONDUCTOR SOLUTIONS CORPORATION from the patent "Imaging unit,
lens barrel, and portable terminal". It has 6 elements and 8 aspheric surfaces. The focal length is
0.84 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 38.031 | 0.4 | 1.5831 / 59.5 | element 1, asphere |
| 3 | 0.682 | 0.6 | air | asphere |
| 4 | 1.418 | 0.9 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 3.612 | 0.19 | air | asphere |
| 6 | infinity | 0.05 | air | stop |
| 7 | 1.427 | 0.74 | 1.53048 / 56 | element 3, asphere |
| 8 | -0.376 | 0.06 | air | asphere |
| 9 | -0.789 | 0.46 | 1.6347 / 23.9 | element 4, asphere |
| 10 | 9.008 | 0.65 | air | asphere |
| 11 | infinity | 0.41 | 1.5163 / 64.1 | element 5 |
| 12 | -10 | 0.05 | 1.514 / 42.8 | element 6 |
| 13 | -10 | -0.037355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -50 | 9.1594E-02 | -4.3298E-02 | 9.0611E-03 | -9.6295E-04 | 5.3811E-05 |
| 3 | -1.0073 | -4.2866E-02 | 3.098E-01 | 3.3406E-01 | -1.1637E+00 | 6.004E-01 |
| 4 | -9.7639 | 2.2056E-01 | -3.9971E-02 | 1.8526E-01 | -3.5313E-01 | 1.9096E-01 |
| 5 | -4.6079 | 5.7221E-01 | 1.3272E+00 | -8.1783E+00 | 2.5511E+01 | -3.2938E+01 |
| 7 | -2.666 | 7.5905E-02 | 4.4468E-01 | 2.6032E+00 | -3.8162E+01 | 1.3486E+02 |
| 8 | -3.8839 | -1.6438E+00 | 3.9491E+00 | -1.3444E+01 | 2.1046E+01 | 2.3469E+00 |
| 9 | -20.091 | -1.6831E-01 | -4.0405E+00 | 7.0058E+00 | -6.1198E+00 | -2.9349E+01 |
| 10 | -50 | -9.8947E-02 | -6.7924E-02 | -1.9606E-01 | 3.116E-01 | -1.3412E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.84 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
