# Miniature camera lens, 4 elements, 2.73 mm

- lens: US11768353B2/embodiment-1
- source: US11768353B2
- example: Embodiment 1, in text.md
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
| 1 | infinity | -0.146 | air | 0 in the patent, stop |
| 2 | 1.4654 | 0.7466 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 240 | 0.1924 | air | 2 in the patent, asphere |
| 4 | -4.4202 | 0.2357 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -541.5728 | 0.2301 | air | 4 in the patent, asphere |
| 6 | -2.4093 | 0.7491 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7138 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.1811 | 0.4786 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.675 | 0.4184 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.489 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.01125 | -0.19449 | 1.743 | -10.179 | 26.746 | -0.6485 | -173.96 | 387.31 | -274.53 |
| 3 | 0 | -0.18317 | -1.043 | 12.653 | -103.61 | 500.02 | -1475.9 | 2633.8 | -2610.6 | 1104.5 |
| 4 | -43.842 | -0.4118 | 0.19413 | -4.3117 | 32.612 | -146.47 | 412.62 | -673.59 | 577.38 | -197.75 |
| 5 | -99 | -0.037143 | -0.44712 | 3.4963 | -17.213 | 59.529 | -134.92 | 192.25 | -156.62 | 55.589 |
| 6 | 2.7366 | 0.14094 | -0.29466 | -0.29957 | 5.5695 | -21.718 | 48.452 | -68.547 | 57.189 | -21.785 |
| 7 | -0.9001 | 0.59356 | -1.6599 | 4.6257 | -9.6537 | 14.121 | -13.56 | 8.2664 | -2.9685 | 0.48398 |
| 8 | -23.8952 | -0.36287 | 0.44986 | -0.45568 | 0.39587 | -0.2415 | 0.094774 | -0.022806 | 0.0030703 | -0.00017741 |
| 9 | -4.9222 | -0.21672 | 0.23025 | -0.19984 | 0.12529 | -0.054682 | 0.016039 | -0.0029883 | 0.0003173 | -1.4555e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.025 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.708 mm and the patent prints 2.73. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
