# Miniature camera lens, 4 elements, 2.78 mm

- lens: US11768353B2/embodiment-7
- source: US11768353B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.78 mm.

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
| 1 | infinity | -0.0793 | air | 0 in the patent, stop |
| 2 | 1.6995 | 0.7269 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 300 | 0.2976 | air | 2 in the patent, asphere |
| 4 | 6.6442 | 0.2345 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4541 | 0.2454 | air | 4 in the patent, asphere |
| 6 | -30 | 0.7964 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.655 | 0.03 | air | 6 in the patent, asphere |
| 8 | -76.7303 | 0.4166 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6708 | 0.5214 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3494 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2493 | -6.14E-02 | 5.1543E-01 | -8.4203E+00 | 7.3313E+01 | -3.9247E+02 | 1.2999E+03 | -2.5927E+03 |
| 3 | 99 | -2.3067E-01 | 9.1841E-01 | -8.2506E+00 | 4.662E+01 | -1.7177E+02 | 4.0567E+02 | -5.8397E+02 |
| 4 | -96.6582 | -6.8263E-01 | 2.7823E+00 | -1.2456E+01 | 3.2745E+01 | -3.2021E+01 | -5.4505E+01 | 2.0751E+02 |
| 5 | 4.5708 | -7.9409E-01 | 3.1718E+00 | -1.2356E+01 | 3.4655E+01 | -6.7986E+01 | 9.3302E+01 | -8.4608E+01 |
| 6 | -99 | -2.9987E-01 | 4.3942E-01 | 1.0472E+00 | -1.1629E+01 | 4.3561E+01 | -9.4601E+01 | 1.2155E+02 |
| 7 | -1.0615 | 8.239E-01 | -3.123E+00 | 1.0537E+01 | -2.6375E+01 | 4.558E+01 | -5.2234E+01 | 3.7508E+01 |
| 8 | -99 | -4.6637E-01 | 8.0965E-01 | -9.3459E-01 | 5.3748E-01 | 1.5687E-02 | -1.9806E-01 | 1.0939E-01 |
| 9 | -5.5315 | -2.5778E-01 | 3.3631E-01 | -3.3212E-01 | 2.1671E-01 | -9.2258E-02 | 2.5115E-02 | -4.1428E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.8496E+03 | -1.325E+03 |
| 3 | 4.6177E+02 | -1.5231E+02 |
| 4 | -2.4707E+02 | 1.0779E+02 |
| 5 | 4.5036E+01 | -1.0578E+01 |
| 6 | -8.4538E+01 | 2.4379E+01 |
| 7 | -1.5126E+01 | 2.5943E+00 |
| 8 | -2.5688E-02 | 2.3215E-03 |
| 9 | 3.6571E-04 | -1.2469E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.032 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.761 mm and the patent prints 2.78. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
