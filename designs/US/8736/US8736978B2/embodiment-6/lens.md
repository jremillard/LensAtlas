# Miniature camera lens, 5 elements, 4.15 mm, f/2.21

- lens: US8736978B2/embodiment-6
- source: US8736978B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.21
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.15 mm at
f/2.21, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.596 | 0.499 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.279 | 0.139 | air | asphere |
| 4 | 2.968 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.685 | 0.423 | air | asphere |
| 6 | -99.958 | 0.349 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.012 | 0.474 | air | asphere |
| 8 | -0.8 | 0.376 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.134 | 0.03 | air | asphere |
| 10 | 2.267 | 1.273 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.27 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.052691 | -5.2216E-04 | 3.3366E-02 | -5.1509E-02 | -1.2383E-02 | 9.9599E-02 | -7.7512E-02 | 0 |
| 3 | -11.534 | -7.699E-02 | 1.1069E-01 | -8.3833E-02 | -1.3706E-02 | 4.2875E-02 | -3.6527E-02 | 0 |
| 4 | -30.508 | -1.0736E-01 | 1.1952E-01 | 2.5596E-02 | -1.3525E-01 | 4.4865E-02 | 1.5158E-02 | 0 |
| 5 | -7.6861 | 8.7491E-04 | 4.7464E-02 | 1.4629E-01 | -2.4368E-01 | 1.5329E-01 | -2.4257E-02 | 0 |
| 6 | -90 | -1.0193E-01 | -3.8009E-02 | 2.7892E-03 | 2.8242E-03 | 2.0743E-02 | 6.1198E-02 | -4.847E-02 |
| 7 | 2.7898 | -3.7301E-02 | -4.6685E-02 | 1.8609E-02 | 3.3412E-02 | -2.6622E-03 | 1.1122E-03 | 0 |
| 8 | -3.5733 | -7.2072E-02 | -1.6007E-02 | 1.2204E-01 | -4.7327E-02 | -7.244E-03 | 2.7367E-03 | 4.6012E-04 |
| 9 | -0.73498 | 1.0941E-01 | -3.5056E-02 | 2.2585E-02 | 9.8266E-03 | -3.217E-03 | -2.6736E-03 | 7.6214E-04 |
| 10 | -22.235 | -1.0898E-01 | 6.5631E-02 | -4.1963E-02 | 2.1065E-02 | -5.8801E-03 | 8.2522E-04 | -4.6114E-05 |
| 11 | -10.04 | -4.8457E-02 | 1.9104E-02 | -7.8145E-03 | 2.1898E-03 | -3.8398E-04 | 3.8102E-05 | -1.5997E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
