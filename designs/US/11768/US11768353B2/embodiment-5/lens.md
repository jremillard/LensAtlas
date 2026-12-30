# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-5
- source: US11768353B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm, with a half field of 40.5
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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | 0 in the patent, stop |
| 2 | 1.6131 | 0.5995 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 350 | 0.2652 | air | 2 in the patent, asphere |
| 4 | 98.8033 | 0.2443 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.0305 | 0.3151 | air | 4 in the patent, asphere |
| 6 | -5.404 | 0.7222 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7468 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.6302 | 0.4028 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6135 | 0.5664 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3944 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.057142 | 0.22909 | -4.1095 | 32.84 | -160.24 | 477.71 | -852.06 | 834.04 | -344.52 |
| 3 | 0 | -0.18474 | -0.25931 | 3.7828 | -31.822 | 152.2 | -432.05 | 722.89 | -658.97 | 252.42 |
| 4 | 0 | -0.35086 | 0.39545 | -2.0987 | 12.862 | -41.886 | 90.739 | -129.73 | 109.07 | -40.391 |
| 5 | 15.7888 | -0.32419 | 1.8039 | -15.36 | 87.097 | -308.5 | 694.04 | -960.33 | 743.78 | -246.46 |
| 6 | 10.8791 | -0.04287 | 0.94022 | -7.1528 | 25.552 | -54.857 | 73.003 | -58.221 | 25.23 | -4.5555 |
| 7 | -1 | 0.7815 | -2.6179 | 7.3749 | -16.133 | 25.37 | -27.134 | 18.589 | -7.2857 | 1.2299 |
| 8 | 0 | -0.49189 | 0.28425 | 0.01295 | -0.11932 | 0.080449 | -0.020241 | -0.0024668 | 0.0022462 | -0.00031417 |
| 9 | -4.4936 | -0.26388 | 0.26529 | -0.21286 | 0.12712 | -0.053728 | 0.015045 | -0.0025451 | 0.00022065 | -6.4463e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.033 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.761 mm and the patent prints 2.79. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
