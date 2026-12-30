# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-3
- source: US11768353B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm.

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
| 1 | infinity | -0.1443 | air | 0 in the patent, stop |
| 2 | 1.4728 | 0.7433 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -500 | 0.1895 | air | 2 in the patent, asphere |
| 4 | -4.4464 | 0.2352 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 800 | 0.2315 | air | 4 in the patent, asphere |
| 6 | -2.3858 | 0.7523 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7118 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.1105 | 0.4775 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6717 | 0.4201 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4907 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.1395E-02 | -1.9826E-01 | 1.7882E+00 | -1.051E+01 | 2.7793E+01 | -6.7821E-01 | -1.831E+02 |
| 3 | 0 | -1.837E-01 | -1.0475E+00 | 1.2727E+01 | -1.0436E+02 | 5.0438E+02 | -1.491E+03 | 2.6644E+03 |
| 4 | -45.7953 | -4.0849E-01 | 2.4827E-01 | -4.8419E+00 | 3.5596E+01 | -1.5808E+02 | 4.413E+02 | -7.1583E+02 |
| 5 | 99 | -3.4677E-02 | -3.6575E-01 | 2.8887E+00 | -1.4515E+01 | 5.1162E+01 | -1.1801E+02 | 1.7119E+02 |
| 6 | 2.6803 | 1.3854E-01 | -2.6649E-01 | -3.2472E-01 | 5.3612E+00 | -2.0632E+01 | 4.5512E+01 | -6.401E+01 |
| 7 | -0.9006 | 5.9691E-01 | -1.677E+00 | 4.7045E+00 | -9.8938E+00 | 1.4589E+01 | -1.4157E+01 | 8.7362E+00 |
| 8 | -24.0026 | -3.5578E-01 | 4.4568E-01 | -4.6048E-01 | 4.0108E-01 | -2.4223E-01 | 9.3706E-02 | -2.2189E-02 |
| 9 | -4.9005 | -2.1483E-01 | 2.2934E-01 | -2.0125E-01 | 1.2782E-01 | -5.6624E-02 | 1.6898E-02 | -3.2124E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.1027E+02 | -2.9267E+02 |
| 3 | 2.6449E+03 | 1.1206E+03 |
| 4 | 6.1112E+02 | -2.0886E+02 |
| 5 | -1.4193E+02 | 5.1185E+01 |
| 6 | 5.3515E+01 | -2.0591E+01 |
| 7 | -3.1688E+00 | 5.1911E-01 |
| 8 | 2.9373E-03 | -1.6687E-04 |
| 9 | 3.4923E-04 | -1.646E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.11 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.701 mm and the patent prints 2.79. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
