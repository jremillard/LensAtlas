# Camera lens, 7 elements, 4.897 mm

- lens: US12140738B2/table-5
- source: US12140738B2
- example: Table 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.897
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 3 aspheric surfaces. The focal length is 4.897 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.159 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.800182348 | 0.69 | 1.546 / 56.114 | element 1, asphere |
| 2 | 7.047112829 | 0.025 | air | asphere |
| 3 | 4.18239827 | 0.299 | 1.667 / 20.353 | element 2, asphere |
| 4 | 2.767121852 | 0.318 | air | , conic |
| 5 | -25.27679923 | 0.476 | 1.546 / 56.114 | element 3 |
| 6 | -7.187216894 | 0.104 | air |  |
| 7 | -15.49682442 | 0.341 | 1.644 / 23.517 | element 4 |
| 8 | -30.86072908 | 0.513 | air |  |
| 9 | -6.857286908 | 0.565 | 1.546 / 56.114 | element 5 |
| 10 | -1.831639777 | 0.26 | air |  |
| 11 | -2.149049224 | 0.42 | 1.644 / 23.517 | element 6 |
| 12 | -1.906515498 | 0.05 | air |  |
| 13 | -4.585826603 | 0.664 | 1.546 / 56.114 | element 7 |
| 14 | 2.019126811 | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.834889321861 | 2.15966885312E-02 | 9.16230379014E-04 | 1.28177902669E-02 | -2.47217540441E-02 | 2.90608707311E-02 | -1.93668361452E-02 | 6.66834831818E-03 |
| 2 | 1 | -2.16250236936E-01 | 6.53001618573E-01 | -1.25676596283E+00 | 1.67008308605E+00 | -1.4931580079E+00 | 8.38791917449E-01 | -2.63184738275E-01 |
| 3 | 0.0832454606858 | -2.23828295644E-01 | 6.27105729333E-01 | -1.20305629475E+00 | 1.70820127498E+00 | -1.68520494915E+00 | 1.06447370306E+00 | -3.75130486668E-01 |
| 4 | 0.278401076536 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | -1.10133216451E-03 |
| 2 | 3.45248337388E-02 |
| 3 | 5.49409933601E-02 |
| 4 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8973 | mm | 0.0196 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
