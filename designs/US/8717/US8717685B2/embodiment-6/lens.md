# Miniature camera lens, 6 elements, 3.66 mm, f/2.45

- lens: US8717685B2/embodiment-6
- source: US8717685B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.45
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.66 mm at f/2.45, with a half field of
37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.977 | 0.393 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.007 | 0.021 | air | asphere |
| 3 | infinity | 0.082 | air | stop |
| 4 | 2.22 | 0.258 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.901 | 0.194 | air | asphere |
| 6 | 16.2 | 0.426 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.359 | 0.252 | air | asphere |
| 8 | -0.953 | 0.483 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.055 | 0.05 | air | asphere |
| 10 | 1.387 | 0.26 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.018 | 0.731 | air | asphere |
| 12 | 2.531 | 0.4 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.302 | 0.492 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.448 | -1.459E-02 | 6.1853E-02 | -2.1829E-01 | 2.9158E-01 | -1.7506E-01 | 0 | 0 |
| 2 | -19.927 | -2.77E-01 | 6.6002E-01 | -1.1607E+00 | 1.233E+00 | -6.476E-01 | 0 | 0 |
| 4 | -18.841 | -3.1227E-01 | 6.3095E-01 | -9.2024E-01 | 9.8661E-01 | -8.1862E-01 | 0 | 0 |
| 5 | -13.316 | -2.0014E-01 | 2.7874E-02 | 7.4832E-02 | -3.0239E-01 | -2.8393E-01 | 3.368E-01 | 0 |
| 6 | -20 | -1.7387E-01 | -2.3567E-01 | 3.2134E-01 | -2.0288E-01 | -9.8689E-01 | 1.2906E+00 | 0 |
| 7 | -14.925 | -2.2744E-01 | -1.5607E-01 | 1.9249E-01 | -2.6295E-02 | -3.7794E-01 | 4.2243E-01 | 0 |
| 8 | -4.6061 | -2.7912E-01 | -3.8603E-02 | 3.9895E-01 | -6.8981E-01 | 5.7554E-01 | -1.5985E-01 | 0 |
| 9 | -0.32562 | -1.0861E-01 | 7.8138E-02 | 6.4425E-02 | -1.0972E-01 | 6.1316E-02 | -7.3865E-03 | 0 |
| 10 | -6.7958 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | -0.55821 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.5612 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
