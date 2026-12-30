# Miniature camera lens, 6 elements, 6.9262 mm

- lens: US10989901B2/example-2
- source: US10989901B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.9262
- half_field_deg: 21.848
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 6.9262 mm, with a half
field of 21.848 degrees.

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
- Half field: 21.848 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.450324672 | 0.936653 | 1.536 / 55.650 | element 1, asphere |
| 2 | -11.2040274 | 0.027023 | air | asphere |
| 3 | -16.33022207 | 0.22 | 1.667 / 20.353 | element 2, asphere |
| 4 | 4.200315913 | 0.437132 | air | asphere |
| 5 | 2.075211629 | 0.22 | 1.536 / 55.650 | element 3, asphere |
| 6 | 1.235379194 | 0.15 | air | asphere |
| 7 | 4.957874783 | 0.22 | 1.667 / 20.353 | element 4, asphere |
| 8 | 4.007088066 | 1.617149 | air | asphere |
| 9 | -2.426080348 | 0.4 | 1.536 / 55.650 | element 5, asphere |
| 10 | -19.77431236 | 0.025 | air | asphere |
| 11 | -21.28181615 | 0.642042 | 1.667 / 20.353 | element 6, asphere |
| 12 | -4.409332441 | 0.025 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 14 | infinity | 0.639 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.108999286 | 1.09E-24 | -4.27E-36 | 1E-47 | -1.35E-59 | 1.03E-71 | -4.13E-84 | 6.79E-97 |
| 2 | 0.998803548 | 3.7239208E-02 | 5.04E-05 | -1.97E-03 | 4.29E-04 | -4.23E-05 | 2.03E-06 | -3.86E-08 |
| 3 | 0.473432126 | 2.4067335E-02 | 2.7295735E-02 | -1.9630308E-02 | 5.19754E-03 | -3.06514E-04 | -1.58039E-04 | 2.52E-05 |
| 4 | -0.139419309 | -2.2840984E-02 | 9.0583232E-02 | -1.58336648E-01 | 2.541712E-01 | -2.67349847E-01 | 1.36893052E-01 | -2.5106993E-02 |
| 5 | -6.777058665 | -2.25509683E-01 | 2.18639087E-01 | 8.5773811E-02 | -4.52361137E-01 | 3.69830363E-01 | -1.21185635E-01 | 1.4485107E-02 |
| 6 | 0.138963086 | -4.4649055E-01 | 3.05701589E-01 | 2.5122088E-02 | -9.8661713E-02 | 4.0930784E-02 | -7.08053E-03 | 4.62094E-04 |
| 7 | 0.999999924 | -1.18452535E-01 | -1.47871334E-01 | 3.16026392E-01 | -3.27626633E-01 | 1.69384846E-01 | -4.1821082E-02 | 3.941456E-03 |
| 8 | 4.703740249 | -1.05E-19 | 2.44E-30 | -3.58E-41 | 3.27E-52 | -1.81E-63 | 5.54E-75 | -7.14E-87 |
| 9 | -21.30984089 | -2.46764617E-01 | 1.78313737E-01 | -5.9061686E-02 | 1.1361076E-02 | -1.27409E-03 | 7.68E-05 | -1.93E-06 |
| 10 | -27.08259006 | -1.33021884E-01 | 5.325333E-02 | -1.2231444E-02 | 1.589243E-03 | -1.11E-04 | 3.9E-06 | -5.34E-08 |
| 11 | 97.75024463 | -7.3E-17 | 5.98E-24 | -1.98E-31 | 2.98E-39 | -2.07E-47 | 6.58E-56 | -7.79E-65 |
| 12 | -2.410568354 | -1.78E-45 | 2.94E-67 | -1.33E-89 | 3.14E-112 | -4E-135 | 2.59E-158 | -6.67E-182 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9262 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
