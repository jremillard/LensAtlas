# Miniature camera lens, 5 elements, f/1.88

- lens: US12831099B2/example-2
- source: US12831099B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.88
- half_field_deg: 39.76
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens comprising first to fifth lenses". It has 5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 4.779 mm at f/1.88, with a half field of 39.76 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.542.
- Half field: 39.755 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.253 | 1 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 135.29 | 0.054 | air | asphere |
| 3 | 6.185 | 0.22 | 1.67 / 19.39 | element 2, asphere |
| 4 | 2.874 | 0.636 | air | asphere |
| 5 | 59.117 | 0.756 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -15.027 | 0.497 | air | asphere |
| 7 | -35.37 | 1 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.814 | 0.43 | air | asphere |
| 9 | 9.78 | 0.86 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 1.633 | 0.481 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.213 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.017445 | -5.7196E-04 | 7.1092E-03 | -1.5888E-02 | 1.9639E-02 | -1.4227E-02 | 5.4979E-03 | -9.0919E-04 |
| 2 | 9476.6 | -2.75E-02 | 9.8217E-02 | -1.8841E-01 | 2.37E-01 | -2.0373E-01 | 1.1161E-01 | -3.4213E-02 |
| 3 | 3.7155 | -7.5071E-02 | 1.5984E-01 | -2.7105E-01 | 3.5424E-01 | -3.4049E-01 | 2.311E-01 | -1.0402E-01 |
| 4 | -2.2186 | -3.8285E-02 | 7.3619E-02 | -5.6764E-02 | -2.2473E-03 | 7.3783E-02 | -8.3897E-02 | 4.2607E-02 |
| 5 | 1811.2 | -4.1344E-02 | -1.4302E-02 | 7.6058E-02 | -3.1622E-01 | 7.0857E-01 | -9.7425E-01 | 8.349E-01 |
| 6 | 82.684 | -3.784E-02 | -1.5261E-02 | 1.7138E-02 | -1.4997E-02 | -3.2108E-03 | 1.8288E-02 | -1.7268E-02 |
| 7 | 171.48 | -1.9805E-02 | -2.5993E-02 | 3.8134E-02 | -6.1475E-02 | 7.1234E-02 | -5.7604E-02 | 3.2183E-02 |
| 8 | -0.047244 | -1.6211E-02 | -4.6093E-02 | 1.2895E-01 | -1.8751E-01 | 1.7602E-01 | -1.123E-01 | 4.9747E-02 |
| 9 | 4.5063 | -1.4185E-01 | 9.4881E-03 | 4.3057E-02 | -3.9239E-02 | 2.0856E-02 | -7.5862E-03 | 1.965E-03 |
| 10 | -0.95485 | -1.2961E-01 | 3.229E-02 | 5.1053E-03 | -9.4359E-03 | 4.7152E-03 | -1.4208E-03 | 2.91E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 4.0702E-03 | 1.055E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.8156E-02 | -3.6202E-03 | 0 | 0 | 0 | 0 | 0 |
| 4 | -8.4107E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | -4.3534E-01 | 1.2629E-01 | -1.5541E-02 | 0 | 0 | 0 | 0 |
| 6 | 8.1431E-03 | -1.9994E-03 | 2.057E-04 | 0 | 0 | 0 | 0 |
| 7 | -1.2116E-02 | 2.9943E-03 | -4.6488E-04 | 4.1131E-05 | -1.5834E-06 | 0 | 0 |
| 8 | -1.5363E-02 | 3.2844E-03 | -4.7581E-04 | 4.4558E-05 | -2.4342E-06 | 5.8947E-08 | 0 |
| 9 | -3.6814E-04 | 5.002E-05 | -4.88E-06 | 3.3303E-07 | -1.5085E-08 | 4.0731E-10 | -4.96E-12 |
| 10 | -4.2139E-05 | 4.3642E-06 | -3.213E-07 | 1.6417E-08 | -5.5314E-10 | 1.1047E-11 | -9.9013E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.213 | mm | 0.096 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.779 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.88.
