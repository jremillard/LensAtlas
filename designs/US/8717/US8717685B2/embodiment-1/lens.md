# Miniature camera lens, 6 elements, 3.56 mm, f/1.9

- lens: US8717685B2/embodiment-1
- source: US8717685B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 1.9
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.56 mm at f/1.9, with a half field of
37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.246 | air | stop |
| 2 | 1.949 | 0.446 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.862 | 0.23 | air | asphere |
| 4 | 2.226 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.475 | 0.261 | air | asphere |
| 6 | 7.009 | 0.618 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.634 | 0.173 | air | asphere |
| 8 | -1.098 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.9 | 0.05 | air | asphere |
| 10 | 1.338 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.688 | 0.58 | air | asphere |
| 12 | 2.241 | 0.442 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.233 | 0.492 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21079 | 1.1451E-02 | 2.5687E-02 | -3.4983E-02 | 5.7943E-02 | -3.2893E-02 | 0 | 0 |
| 3 | -20.037 | -4.9813E-02 | 1.1639E-01 | -1.7157E-01 | 1.757E-01 | -1.0031E-01 | 0 | 0 |
| 4 | -18.924 | -1.1623E-01 | -1.899E-02 | -2.199E-02 | 8.0253E-02 | -1.1313E-01 | 0 | 0 |
| 5 | -7.1419 | -4.5882E-02 | -3.9525E-02 | 6.796E-02 | -5.4911E-02 | -2.2726E-02 | 2.1569E-02 | 8.6055E-04 |
| 6 | -23.33 | -4.3962E-02 | 1.0225E-02 | -4.2057E-02 | -4.0466E-02 | 5.8692E-02 | -1.2196E-02 | 9.7129E-06 |
| 7 | -30 | -1.1995E-01 | -5.4695E-02 | 2.2178E-02 | 7.0465E-02 | -7.9291E-02 | 2.5661E-02 | -1.1161E-05 |
| 8 | -6.5178 | -4.1008E-02 | -2.7085E-01 | 7.379E-01 | -6.4881E-01 | 2.6964E-01 | -4.6606E-02 | 0 |
| 9 | -0.61771 | -6.0885E-02 | -1.7442E-02 | 2.6993E-01 | -2.377E-01 | 9.1232E-02 | -1.3824E-02 | 0 |
| 10 | -9.3057 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 1.8663 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -10.5 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.46 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
