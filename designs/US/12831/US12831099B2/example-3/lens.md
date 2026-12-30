# Miniature camera lens, 5 elements, f/1.88

- lens: US12831099B2/example-3
- source: US12831099B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.88
- half_field_deg: 29.02
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens comprising first to fifth lenses". It has 5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 7.219 mm at f/1.88, with a half field of 29.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.84.
- Half field: 29.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.492 | 1.081 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 18.344 | 0.005 | air | asphere |
| 3 | 12.061 | 0.383 | 1.67 / 19.39 | element 2, asphere |
| 4 | 6.555 | 0.458 | air | asphere |
| 5 | 231.335 | 1.259 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -67.162 | 0.823 | air | asphere |
| 7 | -23.447 | 1 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -34.104 | 0.498 | air | asphere |
| 9 | 16.188 | 0.997 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 2.703 | 0.462 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.521 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.26697 | -2.8425E-03 | 2.5939E-03 | -8.461E-03 | 1.1213E-02 | -8.6735E-03 | 3.9661E-03 | -1.0707E-03 |
| 2 | 46.003 | -2.1076E-01 | 5.0626E-01 | -7.0776E-01 | 6.1111E-01 | -3.3581E-01 | 1.1754E-01 | -2.5367E-02 |
| 3 | 11.489 | -1.78E-01 | 4.6791E-01 | -7.0559E-01 | 6.6317E-01 | -3.9747E-01 | 1.5203E-01 | -3.5894E-02 |
| 4 | -0.26399 | 8.6805E-03 | 1.334E-02 | -1.7078E-02 | 2.0826E-02 | -1.5208E-02 | 7.6622E-03 | -2.5459E-03 |
| 5 | 99 | 2.1134E-03 | -5.3539E-03 | 1.2828E-02 | -1.1374E-02 | 4.2896E-03 | 1.1281E-03 | -1.6162E-03 |
| 6 | -99 | -1.1926E-02 | 1.3596E-02 | -2.7596E-02 | 3.1893E-02 | -2.342E-02 | 1.0735E-02 | -2.9849E-03 |
| 7 | -98.969 | -3.0234E-02 | -4.2082E-02 | 1.3696E-01 | -2.4341E-01 | 2.4977E-01 | -1.5685E-01 | 5.9165E-02 |
| 8 | -98.881 | -9.4802E-02 | 9.095E-02 | -1.1739E-01 | 1.0199E-01 | -5.6517E-02 | 1.935E-02 | -3.9152E-03 |
| 9 | 2.7658 | -1.8264E-01 | 1.1925E-01 | -1.1974E-01 | 9.5565E-02 | -5.0654E-02 | 1.6951E-02 | -3.4058E-03 |
| 10 | -0.9782 | -1.2468E-01 | 5.3263E-02 | -1.9192E-02 | 4.914E-03 | -8.4738E-04 | 9.585E-05 | -6.8125E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.5543E-04 | -9.3896E-06 |
| 2 | 3.0764E-03 | -1.6038E-04 |
| 3 | 4.7651E-03 | -2.7209E-04 |
| 4 | 5.3274E-04 | -5.3953E-05 |
| 5 | 5.5112E-04 | -6.6189E-05 |
| 6 | 4.5426E-04 | -2.8859E-05 |
| 7 | -1.2316E-02 | 1.0833E-03 |
| 8 | 4.2214E-04 | -1.8202E-05 |
| 9 | 3.7187E-04 | -1.6813E-05 |
| 10 | 2.7527E-07 | -4.807E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.521 | mm | 0.14 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 7.219 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.88.
