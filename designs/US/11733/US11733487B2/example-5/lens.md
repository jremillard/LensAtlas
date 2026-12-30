# Miniature camera lens, 6 elements, 5.49 mm, f/1.85

- lens: US11733487B2/example-5
- source: US11733487B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.49 mm at f/1.85, with a
half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6863 | air | 0 in the patent, stop |
| 2 | 1.937 | 1.0745 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.2711 | 0.1918 | air | 2 in the patent, asphere |
| 4 | -12.7936 | 0.2534 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | -24.4261 | 0.353 | air | 4 in the patent, asphere |
| 6 | 24.6087 | 0.2286 | 1.62 / 26 | 5 in the patent, element 3, asphere |
| 7 | 8.9259 | 0.2782 | air | 6 in the patent, asphere |
| 8 | 11.1748 | 0.3357 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 8.357 | 0.4304 | air | 8 in the patent, asphere |
| 10 | 7.3859 | 0.5486 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -5.0378 | 0.7733 | air | 10 in the patent, asphere |
| 12 | 12.0546 | 0.5 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | 1.8128 | 0.7018 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.221 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.3722 | -0.0065635 | 0.00049892 | -0.0010957 | -0.0063282 | 0.011792 | -0.0099584 | 0.0042116 | -0.00083723 | 4.7146e-05 |
| 3 | -48.1127 | 0.026865 | -0.025008 | -0.024481 | 0.099061 | -0.16012 | 0.14662 | -0.07789 | 0.022316 | -0.0026565 |
| 4 | 0 | -0.019883 | 0.036186 | -0.068566 | 0.16737 | -0.24887 | 0.22488 | -0.1209 | 0.035384 | -0.0042873 |
| 5 | 66.9741 | -0.0055878 | 0.033048 | 0.03166 | -0.16716 | 0.39709 | -0.52226 | 0.39211 | -0.15762 | 0.02647 |
| 6 | 99 | -0.11019 | 0.17412 | -0.56389 | 1.2502 | -1.8562 | 1.7571 | -1.016 | 0.32492 | -0.04372 |
| 7 | -3.9627 | -0.11744 | 0.12108 | -0.16746 | 0.12528 | -0.017895 | -0.069628 | 0.070822 | -0.029311 | 0.0047291 |
| 8 | -99 | -0.12442 | 0.053962 | 0.056489 | -0.17504 | 0.2072 | -0.14541 | 0.061615 | -0.014445 | 0.0014335 |
| 9 | -87.3503 | -0.12248 | 0.062812 | -0.026796 | 0.0093682 | -0.0041058 | 0.0022063 | -0.00071773 | 0.00010649 | -5.2754e-06 |
| 10 | -92.5096 | -0.0137 | -0.02789 | 0.023685 | -0.011569 | 0.0039568 | -0.0010018 | 0.00016873 | -1.5736e-05 | 5.9726e-07 |
| 11 | -56.6608 | -0.063576 | 0.039138 | -0.026327 | 0.015766 | -0.0060571 | 0.0013847 | -0.0001841 | 1.32e-05 | -3.9527e-07 |
| 12 | -28.4442 | -0.22839 | 0.10776 | -0.029494 | 0.0054502 | -0.00069486 | 6.0098e-05 | -3.3614e-06 | 1.0956e-07 | -1.5788e-09 |
| 13 | -9.8865 | -0.092684 | 0.036712 | -0.0094526 | 0.0016623 | -0.00020446 | 1.7195e-05 | -9.3485e-07 | 2.9427e-08 | -4.0471e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.11 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.395 mm and the patent prints 5.49. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
