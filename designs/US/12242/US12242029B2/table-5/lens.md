# Miniature camera lens, 3 elements, 1.0242 mm

- lens: US12242029B2/table-5
- source: US12242029B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0242
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.0242 mm.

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
- Field: image heights up to 1.874.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1468 | 0.2604 | 1.540 / 56.0 | element 1, asphere |
| 2 | -0.9711 | 0.2122 | air | asphere |
| 3 | -0.3756 | 0.22 | 1.652 / 20.4 | element 2, asphere |
| 4 | -2.4727 | 0.0404 | air | asphere |
| 5 | 0.2858 | 0.2515 | 1.652 / 20.4 | element 3, asphere |
| 6 | 0.4793 | 0.1656 | air | asphere |
| 7 | infinity | 0 | 1.517 / 64.2 | filter or cover glass |
| 8 | infinity | 0.3864 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -50.459 | 5.3081E+00 | -5.7496E+02 | 4.7656E+04 | -2.7391E+06 | 1.056E+08 | -2.8096E+09 | 5.2656E+10 | -7.0236E+11 | 6.6679E+12 |
| 2 | 8.8944 | -1.3525E+00 | 1.2181E+01 | -9.3366E+02 | 6.8822E+04 | -2.6568E+06 | 6.479E+07 | -1.0018E+09 | 1.002E+10 | -6.6377E+10 |
| 3 | -2.8177 | -4.1835E+00 | 5.7142E+02 | -6.587E+04 | 4.6525E+06 | -2.1713E+08 | 7.0326E+09 | -1.6167E+11 | 2.6687E+12 | -3.1692E+13 |
| 4 | 33.27 | -4.0138E+01 | 1.4479E+03 | -4.3263E+04 | 1.0502E+06 | -2.0407E+07 | 3.1827E+08 | -3.9402E+09 | 3.7926E+10 | -2.7633E+11 |
| 5 | -10.2426 | -2.5093E+00 | 5.6131E+00 | 4.0537E+01 | -3.8702E+02 | 1.695E+03 | -4.8802E+03 | 9.8165E+03 | -1.3868E+04 | 1.3703E+04 |
| 6 | -1.75251 | -5.6981E+00 | 1.1929E+01 | 8.1495E+01 | -1.066E+03 | 5.9094E+03 | -1.9795E+04 | 4.1769E+04 | -5.1921E+04 | 2.4402E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0242 | mm | 0.0041 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
