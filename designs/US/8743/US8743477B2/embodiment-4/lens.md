# Miniature camera lens, 6 elements, 2.88 mm, f/2.07

- lens: US8743477B2/embodiment-4
- source: US8743477B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.07
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.88 mm at f/2.07, with a
half field of 43.8 degrees.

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
- Half field: 43.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.503 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.027 | 0.05 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 1.451 | 0.423 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.874 | 0.181 | air | asphere |
| 6 | 3.092 | 0.647 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.562 | 0.114 | air | asphere |
| 8 | -1.139 | 0.297 | 1.64 / 23.3 | element 4, asphere |
| 9 | -3.448 | 0.053 | air | asphere |
| 10 | 3.294 | 0.847 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.789 | 0.045 | air | asphere |
| 12 | 4.479 | 0.438 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.641 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -4.8566E-02 | 6.1468E-02 | 8.9899E-01 | -3.4143E+00 | 4.5956E+00 | -2.2532E+00 |
| 2 | 0 | -5.0425E-01 | 1.3496E+00 | -1.9909E+00 | 6.391E-01 | 6.6949E-01 | -3.4243E-01 |
| 4 | -9.1849 | -2.6385E-01 | 9.0015E-01 | -1.5989E+00 | -1.0901E+00 | 6.4187E+00 | -6.2394E+00 |
| 5 | -5.573 | -1.5591E-01 | 2.3442E-01 | -5.4893E-01 | 5.609E-01 | -4.5417E-01 | 1.1753E-01 |
| 6 | -2.1551 | -1.5091E-01 | 2.246E-02 | -5.3929E-02 | -1.6749E-01 | 1.66E-01 | -3.5363E-02 |
| 7 | -1.0379 | -7.3607E-03 | -1.6557E-01 | -1.0216E-02 | -9.2205E-03 | 8.2787E-02 | -4.364E-02 |
| 8 | -1.4291 | 4.6545E-01 | -7.9975E-01 | 1.091E+00 | -1.011E+00 | 5.6728E-01 | -1.4695E-01 |
| 9 | 1.4928 | 1.5909E-01 | -2.1981E-01 | 3.3885E-01 | -2.6152E-01 | 9.9755E-02 | -1.5421E-02 |
| 10 | -17.928 | -1.6311E-01 | 1.8828E-01 | -1.0795E-01 | 1.6687E-02 | 7.0809E-03 | -2.0493E-03 |
| 11 | -4.4893 | -5.4798E-02 | -6.4161E-03 | 1.1093E-01 | -8.5048E-02 | 2.5654E-02 | -2.7694E-03 |
| 12 | -50 | -9.3661E-02 | 4.0192E-02 | -8.3267E-03 | 3.8568E-04 | 1.7023E-04 | -2.1587E-05 |
| 13 | -4.6155 | -7.03E-02 | 2.7016E-02 | -7.4173E-03 | 1.1647E-03 | -9.6559E-05 | 3.3022E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
