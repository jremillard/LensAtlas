# Miniature camera lens, 6 elements, 2.65 mm, f/2.2

- lens: US8743477B2/embodiment-7
- source: US8743477B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.65
- f_number: 2.2
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.65 mm at f/2.2, with a
half field of 44.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.355 | 0.22 | 1.583 / 30.2 | element 1, asphere |
| 2 | 1.562 | 0.095 | air | asphere |
| 3 | infinity | 0.015 | air | stop |
| 4 | 1.82 | 0.466 | 1.53 / 55.8 | element 2, asphere |
| 5 | -13.839 | 0.233 | air | asphere |
| 6 | 1.984 | 0.357 | 1.543 / 56.5 | element 3, asphere |
| 7 | 6.983 | 0.344 | air | asphere |
| 8 | -0.793 | 0.271 | 1.632 / 23.4 | element 4, asphere |
| 9 | -1.879 | 0.055 | air | asphere |
| 10 | 3.206 | 0.779 | 1.514 / 56.8 | element 5, asphere |
| 11 | -0.928 | 0.035 | air | asphere |
| 12 | 1.984 | 0.458 | 1.543 / 56.5 | element 6, asphere |
| 13 | 0.663 | 0.68 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -25.499 | -8.0964E-02 | 7.943E-02 | -1.0736E-01 | -1.4677E+00 | 3.7323E+00 | -2.7113E+00 |
| 2 | 0.74238 | -5.1886E-01 | 7.4932E-01 | -1.3842E+00 | 6.4767E-01 | 4.2108E-01 | -3.9048E-01 |
| 4 | -1.901 | -2.6405E-01 | 6.2672E-01 | -1.1857E+00 | -6.3049E-01 | 3.6998E+00 | -3.3184E+00 |
| 5 | 3 | -3.3119E-01 | 2.651E-01 | -3.9701E-01 | 2.7648E-01 | -2.6091E-01 | 6.1624E-02 |
| 6 | -5.4738 | -1.8193E-01 | -7.3299E-02 | -7.2506E-02 | -6.8043E-02 | 2.1137E-01 | -5.2655E-02 |
| 7 | -30 | -1.0934E-02 | -2.3503E-01 | -2.4757E-03 | -1.3548E-03 | 6.8763E-02 | -6.9943E-03 |
| 8 | -1.1164 | 4.4428E-01 | -7.8722E-01 | 1.0795E+00 | -1.0099E+00 | 5.7929E-01 | -1.3975E-01 |
| 9 | 0.098599 | 1.5023E-01 | -2.357E-01 | 3.4318E-01 | -2.547E-01 | 1.0088E-01 | -1.7744E-02 |
| 10 | -9.3158 | -1.9073E-01 | 1.9809E-01 | -1.0799E-01 | 1.1991E-02 | 6.983E-03 | -2.4603E-03 |
| 11 | -3.9561 | -5.217E-02 | -1.3589E-02 | 1.0671E-01 | -8.4598E-02 | 2.5655E-02 | -2.5662E-03 |
| 12 | -17.986 | -1.394E-01 | 4.2326E-02 | -5.2748E-03 | 2.2145E-04 | 2.1452E-05 | -1.7359E-05 |
| 13 | -3.8861 | -8.7255E-02 | 2.9963E-02 | -6.7074E-03 | 8.1031E-04 | -4.2624E-05 | -1.1602E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.65 | mm | 0.0106 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
