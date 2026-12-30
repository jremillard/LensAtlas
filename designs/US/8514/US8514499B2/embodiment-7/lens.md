# Miniature camera lens, 6 elements, 5.63 mm, f/2.55

- lens: US8514499B2/embodiment-7
- source: US8514499B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.63
- f_number: 2.55
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.63 mm at f/2.55, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.315 | air | stop |
| 2 | 2.023364 | 0.771 | 1.53 / 55.8 | element 1, asphere |
| 3 | 32.259952 | 0.132 | air | asphere |
| 4 | 9.449957 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.537988 | 0.556 | air | asphere |
| 6 | -6.448415 | 0.582 | 1.53 / 55.8 | element 3, asphere |
| 7 | -4.961605 | 0.706 | air | asphere |
| 8 | -1.28773 | 0.295 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.769275 | 0.07 | air | asphere |
| 10 | 8.841707 | 0.635 | 1.53 / 55.8 | element 5, asphere |
| 11 | -2.144522 | 0.473 | air | asphere |
| 12 | 12.820513 | 0.44 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.570346 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.259665 | 8.43394E-05 | -6.58281E-03 | 1.25885E-02 | -1.66406E-02 | 1.08772E-02 | -3.7448E-03 |
| 3 | -1 | -3.94344E-02 | 4.37983E-02 | -1.56098E-02 | -2.55775E-02 | 2.37757E-02 | -8.08236E-03 |
| 4 | -28.9526 | -9.70345E-02 | 1.33975E-01 | -7.47482E-02 | -3.57395E-03 | 2.29013E-02 | -8.52593E-03 |
| 5 | -18.2997 | -2.86117E-02 | 8.5684E-02 | -5.29805E-02 | 1.42653E-02 | 3.42273E-03 | -1.27936E-03 |
| 6 | -1 | -7.9151E-02 | -7.77148E-03 | 2.39837E-04 | 5.77263E-03 | -6.67915E-03 | 1.38065E-03 |
| 7 | -1 | -4.43022E-02 | -1.05731E-02 | 2.67464E-03 | 1.11472E-03 | -4.41976E-04 | -8.71899E-05 |
| 8 | -1.60994 | 1.41314E-01 | -1.86935E-01 | 1.22331E-01 | -5.87355E-02 | 1.67381E-02 | -1.97537E-03 |
| 9 | -0.445646 | 7.11645E-02 | -6.02009E-02 | 3.30779E-02 | -1.51063E-02 | 3.86235E-03 | -3.29963E-04 |
| 10 | -38.6538 | -8.43312E-02 | 4.10163E-02 | -1.41375E-02 | 1.98904E-03 | -1.45339E-04 | 6.48457E-06 |
| 11 | -9.9346 | -2.67922E-02 | 1.53677E-03 | 6.21595E-03 | -3.27966E-03 | 5.99908E-04 | -3.7435E-05 |
| 12 | -1 | -5.26529E-02 | 9.51974E-03 | -7.08344E-04 | 1.4338E-06 | 3.11537E-06 | -1.45544E-07 |
| 13 | -6.20846 | -3.3379E-02 | 6.13926E-03 | -9.02229E-04 | 7.77887E-05 | -3.50535E-06 | 5.89261E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.63 | mm | 0.0225 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
