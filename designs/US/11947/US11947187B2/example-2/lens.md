# Miniature camera lens, 8 elements, 9.63 mm, f/2.09

- lens: US11947187B2/example-2
- source: US11947187B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.63
- f_number: 2.09
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 9.63 mm at f/2.09, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.1445 | air | 0 in the patent, stop |
| 2 | 2.8255 | 1.2572 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 12.1629 | 0.05 | air | 2 in the patent, asphere |
| 4 | 15.6232 | 0.33 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 5.9032 | 0.2725 | air | 4 in the patent, asphere |
| 6 | 9.6462 | 0.4197 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 11.0927 | 0.5435 | air | 6 in the patent, asphere |
| 8 | 83.1 | 0.33 | 1.57 / 37.4 | 7 in the patent, element 4, asphere |
| 9 | 26.8408 | 0.1184 | air | 8 in the patent, asphere |
| 10 | 49.7562 | 0.4198 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 99.065 | 0.7913 | air | 10 in the patent, asphere |
| 12 | 27.0876 | 0.4163 | 1.57 / 37.4 | 11 in the patent, element 6, asphere |
| 13 | 175.6577 | 0.9427 | air | 12 in the patent, asphere |
| 14 | 8.2987 | 0.448 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 25.9844 | 1.2106 | air | 14 in the patent, asphere |
| 16 | -4.058 | 0.3637 | 1.54 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 63.0299 | 0.5417 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.9271 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0466 | 0.00016119 | -0.00025157 | 0.0001033 | 8.4814e-05 | -0.00010953 | 5.0786e-05 | -1.2402e-05 | 1.5886e-06 | -8.6559e-08 |
| 3 | 2.1277 | -0.0083738 | 0.010966 | -0.0081343 | 0.0037985 | -0.00098982 | 0.00012472 | -3.1161e-06 | -7.0352e-07 | 3.9078e-08 |
| 4 | 12.7333 | -0.0065049 | 0.013386 | -0.010527 | 0.0057366 | -0.0020279 | 0.00049289 | -8.5332e-05 | 9.6754e-06 | -5.1509e-07 |
| 5 | 1.8682 | -0.00056304 | 0.0078769 | -0.007034 | 0.0059339 | -0.0033254 | 0.0012728 | -0.00029445 | 3.5208e-05 | -1.529e-06 |
| 6 | 17.1463 | -0.010237 | 0.0046143 | -0.0035853 | 0.0043183 | -0.0028722 | 0.001227 | -0.0003058 | 3.9198e-05 | -1.9302e-06 |
| 7 | 17.5167 | -0.0077308 | -0.00047151 | 0.0063386 | -0.0082798 | 0.0069294 | -0.0034921 | 0.0010554 | -0.00017609 | 1.252e-05 |
| 8 | 50 | -0.013012 | -0.0087616 | 0.007185 | -0.0059295 | 0.0035435 | -0.0013272 | 0.00029771 | -3.6302e-05 | 1.744e-06 |
| 9 | 15.5874 | -0.019604 | 0.0034476 | -0.0061647 | 0.0039032 | -0.0022053 | 0.0010999 | -0.00034508 | 5.6281e-05 | -3.713e-06 |
| 10 | 4.7951 | -0.030498 | 0.0129 | -0.0074333 | 0.0024584 | -0.0010317 | 0.00058643 | -0.0002039 | 3.3938e-05 | -2.1536e-06 |
| 11 | 50 | -0.029932 | 0.010859 | -0.0064995 | 0.0033213 | -0.0014241 | 0.00044646 | -9.0585e-05 | 1.0259e-05 | -4.8028e-07 |
| 12 | -58.026 | -0.027623 | -0.0012285 | 0.0034539 | -0.0020673 | 0.00063701 | -0.00011243 | 1.1357e-05 | -6.2422e-07 | 1.6074e-08 |
| 13 | 50 | -0.024962 | -0.0013385 | 0.0033309 | -0.0015653 | 0.00041057 | -6.2811e-05 | 5.5768e-06 | -2.6777e-07 | 5.401e-09 |
| 14 | 1.3581 | -0.0027884 | -0.011878 | 0.0033476 | -0.00057311 | 6.5455e-05 | -4.6771e-06 | 1.9606e-07 | -4.3537e-09 | 3.8982e-11 |
| 15 | 27.8293 | 0.01249 | -0.014021 | 0.0037704 | -0.00063937 | 7.4818e-05 | -5.8354e-06 | 2.8416e-07 | -7.7469e-09 | 8.9925e-11 |
| 16 | -1.2699 | -0.006595 | 0.0012848 | -4.6981e-05 | -2.9094e-06 | 3.7224e-07 | -1.774e-08 | 4.6433e-10 | -6.5941e-12 | 3.9783e-14 |
| 17 | 50 | -0.017256 | 0.0032104 | -0.00040046 | 3.3461e-05 | -1.9173e-06 | 7.4914e-08 | -1.905e-09 | 2.8215e-11 | -1.8298e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.63 | mm | 0.19 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 9.468 mm and the patent prints 9.63. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
