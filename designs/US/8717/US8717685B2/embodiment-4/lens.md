# Miniature camera lens, 6 elements, 3.55 mm, f/2

- lens: US8717685B2/embodiment-4
- source: US8717685B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.55 mm at f/2, with a half field of
38.1 degrees.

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
| 1 | 2.145 | 0.501 | 1.544 / 55.9 | element 1, asphere |
| 2 | 9.144 | 0.031 | air | asphere |
| 3 | infinity | 0.092 | air | stop |
| 4 | 1.835 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.488 | 0.308 | air | asphere |
| 6 | -48.254 | 0.629 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.442 | 0.219 | air | asphere |
| 8 | -1 | 0.25 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.678 | 0.053 | air | asphere |
| 10 | 1.383 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.807 | 0.597 | air | asphere |
| 12 | 1.723 | 0.32 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.022 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.408 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.35301 | 1.6027E-03 | 3.5779E-02 | -9.4453E-02 | 1.3773E-01 | -7.452E-02 | 0 | 0 |
| 2 | -1 | -2.098E-01 | 4.8042E-01 | -6.2558E-01 | 4.1284E-01 | -1.2953E-01 | 0 | 0 |
| 4 | -14.387 | -2.0227E-01 | 2.4971E-01 | -1.6181E-01 | -7.6341E-02 | 1.4483E-02 | 0 | 0 |
| 5 | -6.4675 | -1.3637E-01 | 1.364E-01 | 4.0601E-02 | -2.3242E-01 | 8.9732E-02 | 2.1297E-02 | 0 |
| 6 | 0 | -7.8051E-02 | -5.2011E-02 | 8.6959E-02 | -9.0267E-02 | 9.0669E-02 | -2.1326E-02 | 0 |
| 7 | -30 | -2.4535E-01 | 1.968E-02 | 2.9556E-03 | 6.4648E-02 | -5.3463E-02 | 1.892E-02 | 0 |
| 8 | -6.2794 | -8.8481E-02 | -3.316E-01 | 7.761E-01 | -6.3596E-01 | 2.6963E-01 | -5.103E-02 | 0 |
| 9 | -0.72521 | -3.5841E-02 | -4.9259E-02 | 2.4192E-01 | -2.1776E-01 | 9.258E-02 | -1.4422E-02 | 0 |
| 10 | -10.569 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 2.7775 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -12.522 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.2272 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
