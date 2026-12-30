# Miniature camera lens, 4 elements, 2.73 mm

- lens: US11768353B2/embodiment-3
- source: US11768353B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.73
- f_number: not given
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.73 mm, with a half field of 40.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.9 degrees.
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

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.011395 | -0.19826 | 1.7882 | -10.51 | 27.793 | -0.67821 | -183.1 | 410.27 | -292.67 |
| 3 | 0 | -0.1837 | -1.0475 | 12.727 | -104.36 | 504.38 | -1491 | 2664.4 | 2644.9 | 1120.6 |
| 4 | -45.7953 | -0.40849 | 0.24827 | -4.8419 | 35.596 | -158.08 | 441.3 | -715.83 | 611.12 | -208.86 |
| 5 | 99 | -0.034677 | -0.36575 | 2.8887 | -14.515 | 51.162 | -118.01 | 171.19 | -141.93 | 51.185 |
| 6 | 2.6803 | 0.13854 | -0.26649 | -0.32472 | 5.3612 | -20.632 | 45.512 | -64.01 | 53.515 | -20.591 |
| 7 | -0.9006 | 0.59691 | -1.677 | 4.7045 | -9.8938 | 14.589 | -14.157 | 8.7362 | -3.1688 | 0.51911 |
| 8 | -24.0026 | -0.35578 | 0.44568 | -0.46048 | 0.40108 | -0.24223 | 0.093706 | -0.022189 | 0.0029373 | -0.00016687 |
| 9 | -4.9005 | -0.21483 | 0.22934 | -0.20125 | 0.12782 | -0.056624 | 0.016898 | -0.0032124 | 0.00034923 | -1.646e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.033 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.701 mm and the patent prints 2.73. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
