# Miniature camera lens, 5 elements, 5.703 mm

- lens: US7710665B2/embodiment-12
- source: US7710665B2
- example: Embodiment 12, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.703
- f_number: not given
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.703 mm, with a half field
of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.588 | 1.16 | 1.583 / 59.5 | element 1, asphere |
| 2 | -9.332 | 0.06 | air | asphere |
| 3 | -59.298 | 0.74 | 1.697 / 55.5 | element 2 |
| 4 | -3.022 | 0.05 | air |  |
| 5 | -3.023 | 0.52 | 1.626 / 35.7 | element 3 |
| 6 | 4.141 | 0.55 | air |  |
| 7 | -8.142 | 1.5 | 1.53 / 55.8 | element 4, asphere |
| 8 | -1.3 | 0.1 | air | asphere |
| 9 | -6.713 | 1.04 | 1.53 / 55.8 | element 5, asphere |
| 10 | 1.943 | 1 | air | asphere |
| 11 | infinity | 0.145 | 1.517 / 64.2 |  |
| 12 | infinity | 0.74013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.503257 | -5.7715464E-04 | -1.5043447E-03 | 2.17141615E-05 | 0 | 0 | 0 |
| 2 | -2.1566473 | 1.0652303E-03 | -1.0862864E-03 | -3.3753821E-04 | 0 | 0 | 0 |
| 7 | -6.427966 | -2.7020876E-03 | -4.3560208E-03 | 2.41747197E-03 | 7.9775377E-05 | -6.0289779E-05 | 0 |
| 8 | -4.620452 | -6.4969274E-02 | 2.4603015E-02 | -5.4739765E-03 | 6.6075937E-04 | 3.34774169E-05 | 0 |
| 9 | -274.99038 | -3.8480857E-02 | 1.8837664E-03 | 4.5889099E-03 | -1.8543626E-03 | 2.93054803E-04 | -1.633359E-05 |
| 10 | -8.229646 | -2.8248956E-02 | 5.382257E-03 | -7.357206E-04 | 4.7602796E-05 | -1.2907503E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.703 | mm | 0.0228 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
