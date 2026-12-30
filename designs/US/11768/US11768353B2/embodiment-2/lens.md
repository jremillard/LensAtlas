# Miniature camera lens, 4 elements, 2.73 mm

- lens: US11768353B2/embodiment-2
- source: US11768353B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.73 mm.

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
| 1 | infinity | -0.1454 | air | 0 in the patent, stop |
| 2 | 1.4679 | 0.7464 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -500 | 0.1915 | air | 2 in the patent, asphere |
| 4 | -4.1753 | 0.2309 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -75.5084 | 0.2311 | air | 4 in the patent, asphere |
| 6 | -2.4084 | 0.7565 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7069 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.2354 | 0.474 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6694 | 0.4195 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4901 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.1334E-02 | -1.9665E-01 | 1.7689E+00 | -1.0368E+01 | 2.7344E+01 | -6.6545E-01 | -1.7917E+02 |
| 3 | 0 | -1.8269E-01 | -1.0389E+00 | 1.2587E+01 | -1.0293E+02 | 4.961E+02 | -1.4624E+03 | 2.6062E+03 |
| 4 | -45.942 | -4.1786E-01 | 2.6049E-01 | -4.6591E+00 | 3.4354E+01 | -1.5275E+02 | 4.2783E+02 | -6.9785E+02 |
| 5 | -99 | -3.0945E-02 | -3.9126E-01 | 3.0912E+00 | -1.5319E+01 | 5.3514E+01 | -1.2253E+02 | 1.7657E+02 |
| 6 | 2.9022 | 1.3234E-01 | -2.1581E-01 | -7.1281E-01 | 6.8809E+00 | -2.4342E+01 | 5.1371E+01 | -6.975E+01 |
| 7 | -0.9023 | 6.3175E-01 | -1.817E+00 | 5.123E+00 | -1.0852E+01 | 1.6148E+01 | -1.5885E+01 | 9.9606E+00 |
| 8 | -21.9879 | -3.5783E-01 | 4.3261E-01 | -4.3354E-01 | 3.7636E-01 | -2.2898E-01 | 8.9309E-02 | -2.1302E-02 |
| 9 | -4.9413 | -2.1223E-01 | 2.2278E-01 | -1.93E-01 | 1.2142E-01 | -5.3353E-02 | 1.5794E-02 | -2.9766E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.0038E+02 | -2.8484E+02 |
| 3 | -2.58E+03 | 1.0901E+03 |
| 4 | 6.0047E+02 | -2.0754E+02 |
| 5 | -1.4567E+02 | 5.2399E+01 |
| 6 | 5.6711E+01 | -2.1395E+01 |
| 7 | -3.6619E+00 | 6.0404E-01 |
| 8 | 2.8379E-03 | -1.621E-04 |
| 9 | 3.2043E-04 | -1.4938E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.037 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.706 mm and the patent prints 2.73. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
