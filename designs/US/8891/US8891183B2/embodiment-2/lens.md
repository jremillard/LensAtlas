# Miniature camera lens, 6 elements, 3.64 mm, f/2.4

- lens: US8891183B2/embodiment-2
- source: US8891183B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.4
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.64 mm at f/2.4, with a half field of 38.1
degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.068 | 0.333 | 1.544 / 55.9 | element 1, asphere |
| 2 | 18.67 | -0.013 | air | asphere |
| 3 | infinity | 0.058 | air | stop |
| 4 | 2.914 | 0.339 | 1.544 / 55.9 | element 2, asphere |
| 5 | 5.018 | 0.245 | air | asphere |
| 6 | 18.235 | 0.371 | 1.535 / 56.3 | element 3, asphere |
| 7 | -5.697 | 0.294 | air | asphere |
| 8 | -0.873 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.347 | 0.03 | air | asphere |
| 10 | 1.522 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.156 | 0.235 | air | asphere |
| 12 | 1.683 | 1.059 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.733 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3924 | -5.25E-02 | -2.0818E-02 | -3.1008E-04 | -3.2839E-02 | 2.3271E-02 | 0 | 0 |
| 2 | -20 | -3.1855E-01 | 7.5068E-01 | -1.3334E+00 | 1.2896E+00 | -5.2782E-01 | 0 | 0 |
| 4 | -13.01 | -3.0303E-01 | 7.4216E-01 | -1.3891E+00 | 1.282E+00 | -5.7226E-01 | 0 | 0 |
| 5 | -20 | -2.2169E-01 | -4.4426E-02 | 1.3708E-02 | -2.6495E-01 | 4.3824E-01 | -2.0015E-01 | 0 |
| 6 | 3 | -1.4398E-01 | -1.4437E-01 | -2.3496E-02 | 2.7381E-01 | -2.6173E-01 | 1.5014E-01 | 0 |
| 7 | -20 | -1.283E-01 | -1.0957E-01 | 1.936E-02 | 1.0559E-01 | -1.9418E-01 | 1.3708E-01 | 0 |
| 8 | -3.4437 | -3.6403E-01 | 6.9955E-02 | 5.7268E-01 | -6.7681E-01 | 4.2769E-01 | -1.193E-01 | 0 |
| 9 | 1.8277 | -3.4389E-01 | 3.2256E-01 | 8.3909E-03 | -7.8808E-02 | 9.4618E-02 | -3.5334E-02 | 0 |
| 10 | -9.4987 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -9.7814 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.6904 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
