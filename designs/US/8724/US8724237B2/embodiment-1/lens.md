# Miniature camera lens, 6 elements, 4.19 mm, f/2.25

- lens: US8724237B2/embodiment-1
- source: US8724237B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.25
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.19 mm at f/2.25, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.148 | air | stop |
| 2 | 2.205 | 0.371 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.543 | 0.151 | air | asphere |
| 4 | 5.497 | 0.524 | 1.535 / 56.3 | element 2, asphere |
| 5 | -3.278 | 0.053 | air | asphere |
| 6 | -20.571 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.143 | 0.418 | air | asphere |
| 8 | 2.544 | 0.302 | 1.634 / 23.8 | element 4, asphere |
| 9 | 2.559 | 0.384 | air | asphere |
| 10 | -6.734 | 0.874 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.018 | 0.214 | air | asphere |
| 12 | -18.113 | 0.563 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.105 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.589 | -1.8071E-02 | -1.5967E-02 | 2.1813E-02 | -4.6214E-02 | 1.8242E-02 | 4.5905E-04 | 0 |
| 3 | -14.38 | -7.1085E-02 | -1.8911E-02 | 1.6202E-02 | 2.7698E-02 | -4.4151E-02 | 1.7411E-02 | 0 |
| 4 | -75.96 | -6.7691E-02 | -2.6848E-02 | 5.9244E-02 | 1.1607E-02 | -2.8157E-02 | 3.3458E-03 | 0 |
| 5 | -14.59 | -1.936E-02 | -1.5316E-01 | 2.6367E-01 | -2.2422E-01 | 9.685E-02 | -1.9795E-02 | 0 |
| 6 | -0.000000000000080867 | 2.5729E-02 | -1.2317E-01 | 1.0096E-01 | -6.4078E-02 | 3.3307E-02 | -6.503E-03 | 0 |
| 7 | 0.72065 | -6.3063E-02 | 6.7563E-02 | -1.3507E-01 | 1.2638E-01 | -5.5035E-02 | 1.0135E-02 | 0 |
| 8 | -8.12 | -9.0656E-02 | 3.1546E-02 | 7.9936E-03 | -2.2982E-02 | 1.1851E-02 | -2.3432E-03 | 0 |
| 9 | -14.557 | -4.0141E-02 | -3.4661E-02 | 4.0779E-02 | -2.4735E-02 | 7.7689E-03 | -1.0589E-03 | 3.1959E-05 |
| 10 | -76.003 | -9.2172E-03 | -1.737E-02 | -1.9051E-02 | 3.0515E-02 | -1.4032E-02 | 2.9893E-03 | -2.6721E-04 |
| 11 | -3.822 | -3.3132E-02 | 7.4665E-04 | -2.2051E-02 | 2.7584E-02 | -1.0737E-02 | 1.8152E-03 | -1.2006E-04 |
| 12 | -7.4034 | 1.7465E-02 | -1.3466E-01 | 1.1126E-01 | -4.503E-02 | 9.8398E-03 | -1.0866E-03 | 4.605E-05 |
| 13 | -5.442 | -5.9954E-02 | 1.6331E-02 | -2.5123E-03 | 1.227E-04 | 1.2152E-05 | -1.5654E-06 | 3.8326E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
