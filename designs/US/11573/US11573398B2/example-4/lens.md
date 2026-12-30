# Miniature camera lens, 6 elements, 5.53 mm, f/1.89

- lens: US11573398B2/example-4
- source: US11573398B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.89
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 5.53 mm at f/1.89, with a
half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.629 | air | 0 in the patent, stop |
| 2 | 1.9315 | 0.9168 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.6639 | 0.1038 | air | 2 in the patent, asphere |
| 4 | 10.9462 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.2953 | 0.381 | air | 4 in the patent, asphere |
| 6 | 61.5627 | 0.4054 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 595.0604 | 0.2844 | air | 6 in the patent, asphere |
| 8 | 30.1016 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 33.0002 | 0.545 | air | 8 in the patent, asphere |
| 10 | 25.077 | 0.7972 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.1097 | 0.4798 | air | 10 in the patent, asphere |
| 12 | -1.3652 | 0.5014 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -72.3997 | 0.6277 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2928 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.071 | 0.00021738 | -0.0078132 | 0.028667 | -0.057231 | 0.06731 | -0.048278 | 0.020587 | -0.0047944 | 0.00046252 |
| 3 | -95.5052 | -0.023712 | 0.01137 | 0.056272 | -0.1467 | 0.18861 | -0.14607 | 0.067731 | -0.017277 | 0.0018628 |
| 4 | 61.0867 | -0.069896 | 0.090321 | -0.089621 | 0.14192 | -0.21798 | 0.21664 | -0.12742 | 0.040765 | -0.005474 |
| 5 | 3.6396 | -0.02881 | 0.017645 | 0.23712 | -0.90359 | 1.9147 | -2.4881 | 1.9439 | -0.8346 | 0.15142 |
| 6 | 99 | -0.060468 | -0.016896 | 0.20323 | -0.79079 | 1.65 | -2.0769 | 1.5656 | -0.65312 | 0.11614 |
| 7 | 99 | -0.084837 | 0.048704 | -0.064423 | 0.03897 | 0.012505 | -0.053853 | 0.050226 | -0.022023 | 0.0038933 |
| 8 | 88.3051 | -0.11816 | 0.077194 | -0.11611 | 0.15239 | -0.14952 | 0.099713 | -0.042024 | 0.010006 | -0.0010224 |
| 9 | 0 | -0.10343 | 0.061703 | -0.070554 | 0.067818 | -0.045081 | 0.019994 | -0.0055341 | 0.00086344 | -5.8354e-05 |
| 10 | 14.2917 | -0.044185 | -0.0018027 | 0.0070775 | -0.011458 | 0.0077018 | -0.0028084 | 0.00057849 | -6.0933e-05 | 2.4435e-06 |
| 11 | -0.8446 | 0.021266 | -0.020983 | 0.018495 | -0.011988 | 0.0049741 | -0.0012136 | 0.00016974 | -1.2683e-05 | 3.9434e-07 |
| 12 | -3.0421 | -0.028075 | 0.0037338 | 0.0018072 | -0.00032317 | -3.276e-05 | 1.4039e-05 | -1.5921e-06 | 8.1948e-08 | -1.6514e-09 |
| 13 | 99 | 0.010649 | -0.014158 | 0.0062346 | -0.0017205 | 0.00030259 | -3.3977e-05 | 2.3445e-06 | -8.9706e-08 | 1.4449e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.14 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.409 mm and the patent prints 5.53. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
