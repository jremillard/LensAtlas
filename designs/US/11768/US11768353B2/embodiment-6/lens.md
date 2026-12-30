# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-6
- source: US11768353B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm, with a half field of 40.4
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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0792 | air | 0 in the patent, stop |
| 2 | 1.7024 | 0.7322 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 300 | 0.2992 | air | 2 in the patent, asphere |
| 4 | 6.8416 | 0.2381 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4218 | 0.2427 | air | 4 in the patent, asphere |
| 6 | 500 | 0.7956 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.6756 | 0.03 | air | 6 in the patent, asphere |
| 8 | 150 | 0.4138 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6771 | 0.5198 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3479 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2635 | -0.063505 | 0.58543 | -9.3963 | 81.346 | -433.03 | 1426.9 | -2833.1 | 3101.2 | -1436.7 |
| 3 | 99 | -0.23233 | 1.0021 | -8.9911 | 51.07 | -189.62 | 451.98 | -658.33 | 528.97 | -178.45 |
| 4 | -98.1336 | -0.70028 | 2.8386 | -11.78 | 26.689 | -8.2783 | -108.88 | 281.61 | -302.19 | 124.88 |
| 5 | 4.405 | -0.84068 | 3.3115 | -12.372 | 33.689 | -65.645 | 91.736 | -86.887 | 49.499 | -12.709 |
| 6 | 99 | -0.33368 | 0.41544 | 1.359 | -12.652 | 46.138 | -99.497 | 127.46 | -88.556 | 25.562 |
| 7 | -1.0407 | 0.68822 | -2.5701 | 8.9248 | -22.867 | 40.242 | -46.791 | 33.993 | -13.838 | 2.3928 |
| 8 | 99 | -0.58632 | 1.102 | -1.3159 | 0.83695 | -0.12201 | -0.1679 | 0.11018 | -0.027335 | 0.0025404 |
| 9 | -5.3765 | -0.28967 | 0.40352 | -0.41097 | 0.27599 | -0.12184 | 0.034865 | -0.0061823 | 0.00061044 | -2.5259e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.034 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.761 mm and the patent prints 2.79. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
