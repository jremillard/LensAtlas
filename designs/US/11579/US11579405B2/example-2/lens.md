# Miniature camera lens, 7 elements, 8.9 mm, f/1.97

- lens: US11579405B2/example-2
- source: US11579405B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9
- f_number: 1.97
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 8.9 mm at f/1.97, with a
half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9605 | air | 0 in the patent, stop |
| 2 | 3.1004 | 1.115 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 13.0395 | 0.2156 | air | 2 in the patent, asphere |
| 4 | 19.2881 | 0.4471 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 7.3805 | 0.3983 | air | 4 in the patent, asphere |
| 6 | 14.8465 | 0.4031 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 20.6847 | 0.45 | air | 6 in the patent, asphere |
| 8 | 90 | 0.4392 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 25.376 | 0.6064 | air | 8 in the patent, asphere |
| 10 | 20.8641 | 0.7631 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 15.0359 | 0.7556 | air | 10 in the patent, asphere |
| 12 | 5.9046 | 1.017 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -36.6045 | 1.6682 | air | 12 in the patent, asphere |
| 14 | -4.4117 | 0.6651 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 10.4516 | 0.5258 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.3136 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -4.7254 | 0.020151 | -0.0024368 | 0.00032754 | 0.00014688 | -0.0001217 | 4.3072e-05 | -8.711e-06 | 9.6706e-07 | -4.7169e-08 |
| 3 | 15.6388 | -0.0022541 | 0.0011258 | -0.001158 | 0.00091949 | -0.00048095 | 0.00015632 | -3.0522e-05 | 3.274e-06 | -1.4946e-07 |
| 4 | 54.5957 | -0.0012804 | 0.0019246 | -0.00076088 | 0.00048822 | -0.00026038 | 9.6815e-05 | -2.1669e-05 | 2.6443e-06 | -1.3507e-07 |
| 5 | 4.6796 | 0.00054741 | 0.0019604 | -1.14e-05 | -0.00043763 | 0.00050259 | -0.0002758 | 8.8424e-05 | -1.5261e-05 | 1.1169e-06 |
| 6 | 54.1233 | -0.0077701 | 0.0011283 | -0.0014391 | 0.0012171 | -0.0007549 | 0.00031218 | -8.2396e-05 | 1.2662e-05 | -8.774e-07 |
| 7 | 98.7361 | -0.008295 | 0.002226 | -0.0025705 | 0.0019914 | -0.0011099 | 0.00041352 | -0.00010016 | 1.4225e-05 | -9.1582e-07 |
| 8 | 99 | -0.021049 | 0.0054161 | -0.0070806 | 0.0059933 | -0.0035163 | 0.0013472 | -0.00032198 | 4.336e-05 | -2.504e-06 |
| 9 | 31.8613 | -0.021278 | 0.0062808 | -0.0053236 | 0.0031967 | -0.0013557 | 0.00038448 | -6.8688e-05 | 6.9808e-06 | -3.0353e-07 |
| 10 | 45.2624 | -0.017942 | 0.0047858 | -0.0012327 | 0.00017897 | -1.5936e-05 | 9.3918e-07 | -1.0664e-07 | 1.6069e-08 | -8.5945e-10 |
| 11 | -92.4672 | -0.019734 | 0.0045946 | -0.00081488 | 9.4365e-05 | -6.627e-06 | 2.0055e-07 | 5.2299e-09 | -4.5261e-10 | 3.7608e-12 |
| 12 | -3.6312 | -0.0098796 | 0.00019869 | 4.9115e-05 | -4.436e-06 | -1.3282e-06 | 2.4383e-07 | -1.7482e-08 | 6.4811e-10 | -1.0395e-11 |
| 13 | 33.5435 | 0.00111 | -0.0014339 | 0.00024392 | -1.5229e-05 | -8.3553e-07 | 1.8437e-07 | -1.1176e-08 | 3.0505e-10 | -3.2068e-12 |
| 14 | -3.7922 | -0.018685 | 0.0028785 | -0.00021523 | 1.0137e-05 | -3.1993e-07 | 6.7816e-09 | -9.2749e-11 | 7.3934e-13 | -2.6085e-15 |
| 15 | -73.7106 | -0.011512 | 0.0015148 | -0.00011736 | 5.5688e-06 | -1.6419e-07 | 2.8137e-09 | -2.2432e-11 | -1.7119e-15 | 7.8482e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9 | mm | 0.26 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 8.673 mm and the patent prints 8.90. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
