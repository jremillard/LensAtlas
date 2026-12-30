# Miniature camera lens, 6 elements, 4.63 mm, f/2.8

- lens: US9146381B2/embodiment-6
- source: US9146381B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 2.8
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.63 mm at f/2.8, with a
half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop |
| 2 | 1.625 | 0.544 | 1.514 / 56.8 | element 1, asphere |
| 3 | 31.52 | 0.227 | air | asphere |
| 4 | -3.105 | 0.22 | 1.633 / 23.4 | element 2, asphere |
| 5 | -317.306 | 0.322 | air | asphere |
| 6 | 4.403 | 0.328 | 1.583 / 30.2 | element 3, asphere |
| 7 | 7.817 | 0.112 | air | asphere |
| 8 | 7.516 | 0.431 | 1.514 / 56.8 | element 4, asphere |
| 9 | 6.632 | 0.587 | air | asphere |
| 10 | 100 | 0.643 | 1.514 / 56.8 | element 5, asphere |
| 11 | -2.015 | 0.335 | air | asphere |
| 12 | 100 | 0.616 | 1.514 / 56.8 | element 6, asphere |
| 13 | 1.348 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4009 | 1.2713E-01 | -2.3463E-02 | -5.2214E-02 | 1.2952E-01 | -1.3096E-01 | 3.9156E-02 | -4.3834E-13 |
| 3 | -50 | 9.6975E-03 | -8.1348E-02 | 2.4233E-01 | -4.7718E-01 | 3.7614E-01 | -1.111E-01 | 3.8441E-13 |
| 4 | -13.448 | 1.0942E-01 | -1.8402E-01 | 3.4788E-01 | -5.6569E-01 | 4.6527E-01 | -1.3348E-01 | -1.1176E-12 |
| 5 | -50 | 1.5589E-01 | -1.5141E-01 | 2.173E-01 | -2.4966E-01 | 1.8162E-01 | -4.4883E-02 | 2.7052E-12 |
| 6 | 3.1408 | -4.871E-02 | -1.2065E-01 | 9.4471E-03 | 2.5827E-01 | -5.1584E-01 | 4.0225E-01 | -1.1628E-01 |
| 7 | -5.9395 | 5.879E-02 | -3.6903E-01 | 4.3764E-01 | -3.0125E-01 | 1.0954E-01 | -1.776E-02 | 2.326E-03 |
| 8 | -2.0297 | 5.3356E-02 | -2.613E-01 | 2.9938E-01 | -1.3986E-01 | 1.1708E-02 | 1.0243E-02 | -2.2981E-03 |
| 9 | 2.3992 | -3.415E-02 | -4.6799E-02 | 6.493E-02 | -2.904E-02 | 4.0778E-03 | -1.1033E-04 | 5.2446E-05 |
| 10 | 48.59 | 2.693E-02 | -5.6796E-02 | 1.6438E-02 | -1.8001E-04 | 1.4633E-04 | -4.0502E-04 | 7.7797E-05 |
| 11 | -12.406 | -5.6048E-02 | 4.4964E-02 | -4.9964E-02 | 2.6628E-02 | -6.0673E-03 | 5.5184E-04 | -1.0924E-05 |
| 12 | -1 | -1.5352E-01 | 4.8779E-02 | -9.1526E-03 | 2.7395E-03 | -7.0473E-04 | 8.8788E-05 | -4.2126E-06 |
| 13 | -6.2112 | -6.9275E-02 | 2.546E-02 | -6.2621E-03 | 9.4408E-04 | -8.6709E-05 | 4.5187E-06 | -1.0457E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
