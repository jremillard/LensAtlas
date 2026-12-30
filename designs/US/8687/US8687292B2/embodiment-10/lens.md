# Miniature camera lens, 6 elements, 3.2 mm, f/2.1

- lens: US8687292B2/embodiment-10
- source: US8687292B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.1
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.2 mm at f/2.1, with a half field
of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.646 | 0.25 | 1.633 / 23.4 | element 1, asphere |
| 2 | 2.353 | 0.165 | air | asphere |
| 3 | infinity | -0.125 | air | stop |
| 4 | 1.825 | 0.493 | 1.535 / 56.3 | element 2, asphere |
| 5 | 11.517 | 0.217 | air | asphere |
| 6 | 22.861 | 0.422 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.932 | 0.283 | air | asphere |
| 8 | -0.814 | 0.395 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.968 | 0.03 | air | asphere |
| 10 | 2.157 | 0.518 | 1.535 / 56.3 | element 5, asphere |
| 11 | 26.055 | 0.171 | air | asphere |
| 12 | 1.402 | 0.751 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.214 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.834 | -7.048E-02 | 2.2492E-01 | -5.2497E-01 | 4.5921E-01 | -1.5691E-01 | 0 | 0 |
| 2 | -4.8095 | -1.0015E-01 | 8.9371E-01 | -1.9763E+00 | 1.7809E+00 | -4.1543E-01 | 0 | 0 |
| 4 | -1.868 | -1.3063E-01 | 7.9423E-01 | -1.7299E+00 | 1.6046E+00 | -5.4239E-01 | 0 | 0 |
| 5 | 0 | -1.9429E-01 | -9.3708E-02 | 1.5989E-01 | -2.0472E-01 | -2.5973E-01 | 3.5845E-01 | 8.9578E-04 |
| 6 | 0 | -2.6177E-01 | -1.2458E-01 | -2.2011E-01 | 4.303E-02 | 2.622E-01 | -4.3999E-02 | -2.5947E-06 |
| 7 | -15.668 | -2.9526E-01 | -1.1239E-01 | -5.7691E-02 | 2.624E-01 | -8.1769E-02 | -6.845E-03 | -1.1701E-05 |
| 8 | -2.3292 | -3.838E-01 | 9.6448E-02 | 4.976E-01 | -6.8021E-01 | 5.4383E-01 | -1.8215E-01 | 0 |
| 9 | 0.55512 | -2.8622E-01 | 2.8447E-01 | -5.4578E-05 | -1.1338E-01 | 5.3163E-02 | 3.2618E-03 | 0 |
| 10 | -14.135 | 7.144E-02 | -1.3602E-01 | 8.2955E-02 | -3.1862E-02 | 6.106E-05 | 1.9378E-03 | 0 |
| 11 | -1 | 2.4203E-01 | -3.6245E-01 | 3.0668E-01 | -1.7315E-01 | 6.0409E-02 | -1.1492E-02 | 8.9578E-04 |
| 12 | -4.2043 | -1.8277E-01 | 3.0499E-02 | 1.8059E-02 | -9.9588E-03 | 2.2856E-03 | -2.3351E-04 | -2.5947E-06 |
| 13 | -2.5566 | -1.8489E-01 | 1.0128E-01 | -4.3474E-02 | 1.292E-02 | -2.4295E-03 | 2.572E-04 | -1.1701E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
