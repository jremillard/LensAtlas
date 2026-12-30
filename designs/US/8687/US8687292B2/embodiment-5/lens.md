# Miniature camera lens, 6 elements, 3.41 mm, f/2.4

- lens: US8687292B2/embodiment-5
- source: US8687292B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2.4
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.41 mm at f/2.4, with a half field
of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.146 | 0.212 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.515 | 0.18 | air | asphere |
| 3 | infinity | -0.116 | air | stop |
| 4 | 1.405 | 0.435 | 1.544 / 55.9 | element 2, asphere |
| 5 | -80.173 | 0.319 | air | asphere |
| 6 | -8.811 | 0.389 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.597 | 0.238 | air | asphere |
| 8 | -0.851 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.745 | 0.03 | air | asphere |
| 10 | 1.792 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.466 | 0.169 | air | asphere |
| 12 | 1.702 | 1.15 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.724 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.46773 | -1.2665E-01 | 2.834E-01 | -5.2068E-01 | 4.0014E-01 | -1.5759E-01 | 0 | 0 |
| 2 | -7.6158 | -1.3674E-01 | 8.788E-01 | -1.9359E+00 | 2.0133E+00 | -7.8813E-01 | 0 | 0 |
| 4 | -4.2382 | -1.7794E-01 | 7.6429E-01 | -1.5854E+00 | 1.5983E+00 | -4.518E-01 | 0 | 0 |
| 5 | -1.4083 | -1.7013E-01 | -4.1169E-02 | 1.4993E-01 | -2.0069E-01 | -9.2114E-02 | 6.4017E-01 | 0 |
| 6 | -1.131 | -2.8012E-01 | -6.8685E-02 | -3.81E-02 | 2.434E-01 | 2.483E-01 | -3.1858E-01 | 0 |
| 7 | -6.7985 | -2.6845E-01 | -1.3804E-01 | 3.3581E-02 | 2.4922E-01 | -9.5127E-02 | -4.4062E-02 | 0 |
| 8 | -2.8534 | -3.4035E-01 | 1.0709E-01 | 4.9964E-01 | -6.6882E-01 | 5.336E-01 | -1.8356E-01 | 0 |
| 9 | 0.13718 | -2.9922E-01 | 3.4277E-01 | 1.6235E-02 | -1.1904E-01 | 4.6393E-02 | 1.4629E-02 | 0 |
| 10 | -8.7808 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 2.9953 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -11.642 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.4477 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
