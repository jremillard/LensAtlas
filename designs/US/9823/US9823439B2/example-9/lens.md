# Miniature camera lens, 5 elements, 4.03 mm, f/2.09

- lens: US9823439B2/example-9
- source: US9823439B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.09
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.03 mm at f/2.09, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.309 | air | stop |
| 2 | 1.454 | 0.599 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 6.011 | 0.052 | air | asphere |
| 4 | 11.135 | 0.235 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 3.984 | 0.413 | air | asphere |
| 6 | -28.836 | 0.31 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -18.091 | 0.557 | air | asphere |
| 8 | 45.466 | 0.659 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -2.257 | 0.081 | air | asphere |
| 10 | 6.204 | 0.58 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.184 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.221 | 4.285E-02 | 3.676E-02 | -8.529E-02 | 8.817E-02 | -4.213E-02 | -2.306E-02 | 0 |
| 3 | 0 | -2.288E-01 | 7.823E-02 | 6.788E-01 | -1.461E+00 | 1.188E+00 | -3.894E-01 | 1.377E-02 |
| 4 | 0 | -2.664E-01 | 3.906E-01 | 3.689E-01 | -1.301E+00 | 1.169E+00 | -2.729E-01 | -7.337E-02 |
| 5 | -11.14 | -4.846E-02 | 4.099E-01 | -8.519E-01 | 2.844E+00 | -5.992E+00 | 6.434E+00 | -2.616E+00 |
| 6 | 0 | -2.365E-01 | 1.547E-01 | -1.07E+00 | 3.659E+00 | -6.371E+00 | 5.532E+00 | -1.79E+00 |
| 7 | 0 | -1.999E-01 | 8.3E-02 | -5.07E-01 | 1.354E+00 | -1.789E+00 | 1.201E+00 | -3.049E-01 |
| 8 | 99 | 1.309E-01 | -1.855E-01 | 7.032E-02 | 6.241E-03 | -2.256E-02 | 8.945E-03 | -1.048E-03 |
| 9 | -7.086 | 3.258E-01 | -3.346E-01 | 1.834E-01 | -6.511E-02 | 1.433E-02 | -1.731E-03 | 8.623E-05 |
| 10 | 0 | -7.647E-02 | -4.924E-02 | 4.319E-02 | -1.258E-02 | 1.806E-03 | -1.275E-04 | 3.445E-06 |
| 11 | -6.504 | -8.871E-02 | 3.026E-02 | -9.753E-03 | 2.056E-03 | -2.336E-04 | 1.156E-05 | -1.005E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
