# Miniature camera lens, 6 elements, 3.45 mm, f/2.04

- lens: US8717685B2/embodiment-5
- source: US8717685B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 2.04
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.45 mm at f/2.04, with a half field of
38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop |
| 2 | 2.949 | 0.348 | 1.544 / 55.9 | element 1, asphere |
| 3 | -93.153 | 0.1 | air | asphere |
| 4 | 1.442 | 0.24 | 1.607 / 26.6 | element 2, asphere |
| 5 | 1.079 | 0.295 | air | asphere |
| 6 | 5.589 | 0.861 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.673 | 0.174 | air | asphere |
| 8 | -0.934 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.961 | 0.05 | air | asphere |
| 10 | 1.101 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.483 | 0.661 | air | asphere |
| 12 | 2.598 | 0.32 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.258 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0759 | 2.6863E-02 | 2.5826E-03 | 2.2007E-02 | -3.1875E-02 | 4.2006E-02 | 0 | 0 |
| 3 | -1 | -8.0097E-02 | 3.6776E-01 | -5.4269E-01 | 3.9632E-01 | -6.7759E-02 | 0 | 0 |
| 4 | -10.476 | -2.378E-02 | -4.056E-02 | -1.0662E-02 | 6.5858E-03 | -1.3808E-02 | 0 | 0 |
| 5 | -4.4907 | -1.0494E-02 | -4.51E-02 | 3.22E-02 | -3.9406E-02 | 9.3518E-03 | 9.485E-04 | 0 |
| 6 | -0.76008 | -2.2086E-02 | 2.3824E-02 | -2.9224E-02 | -4.0165E-02 | 5.261E-02 | -1.3158E-02 | 0 |
| 7 | -30 | -1.5677E-01 | -6.0743E-02 | 4.5091E-02 | 7.4436E-02 | -8.391E-02 | 2.4807E-02 | 0 |
| 8 | -7.0932 | -6.2904E-02 | -3.0573E-01 | 7.5298E-01 | -6.4265E-01 | 2.698E-01 | -4.7907E-02 | 0 |
| 9 | -0.80672 | -5.9013E-02 | 5.771E-03 | 2.2995E-01 | -2.2931E-01 | 1.0103E-01 | -1.7497E-02 | 0 |
| 10 | -9.0065 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 0.98634 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20.449 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.0909 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
