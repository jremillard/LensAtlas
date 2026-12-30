# Miniature camera lens, 6 elements, 5.53 mm, f/1.89

- lens: US11573398B2/example-1
- source: US11573398B2
- example: Example 1, in text.md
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
| 1 | infinity | -0.6269 | air | 0 in the patent, stop |
| 2 | 1.9379 | 0.9177 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.924 | 0.1064 | air | 2 in the patent, asphere |
| 4 | 11.1287 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.1871 | 0.37 | air | 4 in the patent, asphere |
| 6 | 32.6072 | 0.4056 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -3404.8439 | 0.3199 | air | 6 in the patent, asphere |
| 8 | 45.8271 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 28.0669 | 0.5173 | air | 8 in the patent, asphere |
| 10 | 16.3231 | 0.7882 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.2357 | 0.5037 | air | 10 in the patent, asphere |
| 12 | -1.3682 | 0.4995 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -32.056 | 0.6206 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2862 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.003 | 0.0015326 | -0.0085588 | 0.032566 | -0.064599 | 0.07574 | -0.053991 | 0.022849 | -0.0052708 | 0.00050345 |
| 3 | -99 | -0.025363 | 0.012089 | 0.066068 | -0.1751 | 0.22724 | -0.17642 | 0.081824 | -0.020882 | 0.0022553 |
| 4 | 60.8177 | -0.072632 | 0.088957 | -0.056239 | 0.037385 | -0.049016 | 0.055429 | -0.036044 | 0.012293 | -0.001711 |
| 5 | 2.7436 | -0.03237 | 0.025938 | 0.22243 | -0.89022 | 1.9293 | -2.5512 | 2.0249 | -0.88251 | 0.16252 |
| 6 | 82.3359 | -0.060923 | -0.028781 | 0.26919 | -1.0164 | 2.125 | -2.6991 | 2.0581 | -0.86827 | 0.15603 |
| 7 | 98 | -0.081241 | 0.042987 | -0.058281 | 0.036326 | 0.0067611 | -0.04318 | 0.04308 | -0.01989 | 0.0036763 |
| 8 | -74.8105 | -0.12332 | 0.082945 | -0.10545 | 0.11285 | -0.092535 | 0.053844 | -0.020116 | 0.004217 | -0.0003757 |
| 9 | 0 | -0.11913 | 0.077983 | -0.083687 | 0.076652 | -0.050416 | 0.022826 | -0.0065447 | 0.0010549 | -7.2602e-05 |
| 10 | -73.9863 | -0.053717 | -0.00058393 | 0.0090888 | -0.014563 | 0.010089 | -0.0038505 | 0.00084586 | -9.8107e-05 | 4.575e-06 |
| 11 | -0.7945 | 0.0067889 | -0.014698 | 0.01621 | -0.011033 | 0.0045705 | -0.0010882 | 0.00014634 | -1.0377e-05 | 3.0213e-07 |
| 12 | -3.0434 | -0.043221 | 0.020084 | -0.0055993 | 0.0015342 | -0.00031706 | 4.1358e-05 | -3.2061e-06 | 1.3565e-07 | -2.4226e-09 |
| 13 | 59.0515 | 0.011088 | -0.011226 | 0.004586 | -0.0012415 | 0.00021662 | -2.4089e-05 | 1.6381e-06 | -6.1426e-08 | 9.642e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.14 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.406 mm and the patent prints 5.53. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
