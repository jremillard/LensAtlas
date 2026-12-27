# Miniature camera lens, 4 elements, 2.71 mm

- lens: US9989734B2/embodiment-5
- source: US9989734B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.71 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 1.570226694 | 0.446 | 1.544 / 56.09 | element 1, asphere |
| 3 | -29.26501023 | 0.176 | air | asphere |
| 4 | -13.36490248 | 0.459 | 1.636 / 23.89 | element 2, asphere |
| 5 | 4.089913002 | 0.297 | air | asphere |
| 6 | -1.915872103 | 0.5 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.666893923 | 0.025 | air | asphere |
| 8 | 1.88904663 | 0.436 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.626681624 | 0.287 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.13 |  |
| 11 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1370873 | -7.017318E-02 | -1.419323E-01 | -4.460536E-01 | 1.065359E+00 | -2.981852E+00 | 3.392999E-01 | -2.297285E+02 |
| 3 | -0.281144 | -3.317722E-01 | -1.07515E-01 | -1.129993E+00 | 3.561075E+00 | -5.017304E+00 | 2.326448E+00 | 8.045808E+00 |
| 4 | -0.6717562 | -3.275127E-01 | -5.832151E-01 | 1.696151E+00 | -2.553664E+00 | 5.41885E+00 | -4.045887E+00 | -6.30979E+02 |
| 5 | 4.853977 | -4.854974E-02 | -1.853777E-01 | 2.849769E-01 | 2.089337E-01 | -7.101936E-01 | 4.956591E-01 | -7.956394E+01 |
| 6 | -4.387058 | 2.576799E-01 | -7.027565E-01 | 1.407444E+00 | -1.662989E+00 | 1.828188E+00 | -1.778006E+00 | 6.52528E-01 |
| 7 | -1.92901 | 2.483229E-02 | 1.459619E+00 | -1.104967E+01 | 4.0091E+01 | -8.560863E+01 | 1.14705E+02 | -9.356194E+01 |
| 8 | -76.95789 | 9.226352E-02 | -1.10324E+00 | 2.754382E+00 | -3.885477E+00 | 3.453212E+00 | -1.946087E+00 | 6.724747E-01 |
| 9 | -5.401177 | -2.458615E-01 | 2.464583E-01 | -2.16258E-01 | 1.516062E-01 | -8.652785E-02 | 3.730183E-02 | -1.075143E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.385918E+02 | -3.506966E+01 |
| 3 | -1.221506E+00 | 1.406385E-01 |
| 4 | 4.48459E+02 | -1.380228E+02 |
| 5 | 2.631311E+01 | -3.193777E+00 |
| 6 | 3.704785E-01 | -4.192175E-01 |
| 7 | 4.2017E+01 | -7.923677E+00 |
| 8 | -1.298477E-01 | 1.071949E-02 |
| 9 | 1.789162E-03 | -1.287755E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7097 | mm | 0.0108 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.744 | mm | 0.022 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.841 | mm | 0.0387 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.642 | mm | 0.0131 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.957 | mm | 0.0157 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
