# Miniature camera lens, 7 elements, 4.79 mm

- lens: US11740440B2/table-3
- source: US11740440B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.79
- f_number: not given
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.79 mm, with a half field
of 39.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05575 behind surface 3, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.0038 | 0.8292 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.6672 | 0.1115 | air | asphere |
| 4 | 6.8828 | 0.22 | 1.678 / 19.2 | element 2, asphere |
| 5 | 3.5437 | 0.3914 | air | asphere |
| 6 | 17.2405 | 0.4683 | 1.545 / 56.1 | element 3, asphere |
| 7 | 29.6974 | 0.2088 | air | asphere |
| 8 | 9.6988 | 0.295 | 1.667 / 20.4 | element 4, asphere |
| 9 | 9.4856 | 0.3915 | air | asphere |
| 10 | -6.824 | 0.613 | 1.545 / 56.1 | element 5, asphere |
| 11 | -1.8681 | 0.03 | air | asphere |
| 12 | -50.4276 | 0.5112 | 1.545 / 56.1 | element 6, asphere |
| 13 | -12.6314 | 0.4309 | air | asphere |
| 14 | -4.9035 | 0.43 | 1.545 / 56.1 | element 7, asphere |
| 15 | 2.4672 | 0.1292 | air | asphere |
| 16 | infinity | 0.11 | 1.519 / 64.2 |  |
| 17 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.81403 | 1.8458E-02 | -1.587E-02 | 4.0524E-02 | -5.141E-02 | 3.9216E-02 | -1.782E-02 |
| 3 | -28.9884 | -2.351E-02 | -2.064E-02 | 1.24027E-01 | -2.0592E-01 | 1.82963E-01 | -9.391E-02 |
| 4 | 1.796376 | -7.504E-02 | 1.795E-02 | 1.61118E-01 | -3.1503E-01 | 3.03122E-01 | -1.6438E-01 |
| 5 | -1.46222 | -4.309E-02 | -8.73E-03 | 2.18095E-01 | -4.317E-01 | 4.54673E-01 | -2.7134E-01 |
| 6 | 0 | -5.2E-02 | 6.265E-02 | -1.9937E-01 | 3.55711E-01 | -4.0542E-01 | 2.758E-01 |
| 7 | 0 | -8.525E-02 | 6.4392E-02 | -8.459E-02 | 4.4685E-02 | 6.742E-03 | -2.712E-02 |
| 8 | -7.50001 | -1.6399E-01 | 8.4469E-02 | -8.276E-02 | 1.5417E-02 | 6.1135E-02 | -7.142E-02 |
| 9 | -43.3425 | -1.266E-01 | 6.9772E-02 | -7.553E-02 | 5.1084E-02 | -1.523E-02 | -1.17E-03 |
| 10 | -35.8472 | -6.738E-02 | 9.2799E-02 | -1.0368E-01 | 6.6192E-02 | -2.429E-02 | 4.609E-03 |
| 11 | -1.46337 | 2.8986E-02 | -3.645E-02 | 3.3498E-02 | -1.976E-02 | 7.18E-03 | -1.46E-03 |
| 12 | 7.571482 | 9.3447E-02 | -1.3638E-01 | 8.8737E-02 | -3.529E-02 | 8.254E-03 | -1.09E-03 |
| 13 | 7.072576 | 1.09022E-01 | -1.3757E-01 | 7.4103E-02 | -2.415E-02 | 4.937E-03 | -6.1E-04 |
| 14 | -2.95923 | -2.983E-02 | -4.958E-02 | 3.4186E-02 | -9.28E-03 | 1.372E-03 | -1.2E-04 |
| 15 | -1.24296 | -1.4E-09 | 3.9373E-02 | -9.57E-03 | 1.829E-03 | -2.7E-04 | 2.93E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.79 | mm | 0.0192 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
