# Miniature camera lens, 7 elements, 9.03 mm, f/2

- lens: US11579405B2/example-1
- source: US11579405B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.03
- f_number: 2
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 9.03 mm at f/2, with a half
field of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9644 | air | 0 in the patent, stop |
| 2 | 3.0826 | 1.1194 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 12.6565 | 0.207 | air | 2 in the patent, asphere |
| 4 | 18.7427 | 0.4611 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 7.3519 | 0.391 | air | 4 in the patent, asphere |
| 6 | 14.8319 | 0.4076 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 21.2958 | 0.4522 | air | 6 in the patent, asphere |
| 8 | -173.521 | 0.4603 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 36.5598 | 0.5638 | air | 8 in the patent, asphere |
| 10 | 21.3066 | 0.7222 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 17.1068 | 0.7746 | air | 10 in the patent, asphere |
| 12 | 6.1436 | 0.9426 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -42.8565 | 1.7173 | air | 12 in the patent, asphere |
| 14 | -4.3136 | 0.6821 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 11.6051 | 0.5469 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.3344 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -4.6712 | 0.020445 | -0.0027991 | 0.00078046 | -0.0001787 | 2.2991e-05 | 3.0187e-06 | -1.9911e-06 | 3.4221e-07 | -2.2723e-08 |
| 3 | 14.6944 | -0.0024528 | 0.0013154 | -0.0014571 | 0.0011729 | -0.00060681 | 0.00019447 | -3.7494e-05 | 3.9805e-06 | -1.8011e-07 |
| 4 | 52.6837 | -0.0014922 | 0.0016743 | -0.00053352 | 0.00035773 | -0.00020569 | 8.0921e-05 | -1.864e-05 | 2.3145e-06 | -1.1978e-07 |
| 5 | 4.5428 | 0.00014728 | 0.0027439 | -0.0017494 | 0.0015709 | -0.00086881 | 0.00030107 | -5.7943e-05 | 5.3342e-06 | -1.121e-07 |
| 6 | 54.6633 | -0.0079509 | 0.0012422 | -0.0023718 | 0.0025091 | -0.001737 | 0.00076294 | -0.00020676 | 3.1775e-05 | -2.1418e-06 |
| 7 | 99 | -0.0076853 | 0.00041802 | 0.00024856 | -0.00093698 | 0.00078995 | -0.000347 | 8.2256e-05 | -9.694e-06 | 3.9501e-07 |
| 8 | -99 | -0.019923 | 0.003432 | -0.0052139 | 0.0047863 | -0.0030295 | 0.0012379 | -0.00031296 | 4.4357e-05 | -2.6868e-06 |
| 9 | 95.319 | -0.02071 | 0.0055262 | -0.0048233 | 0.0029196 | -0.0012406 | 0.00035227 | -6.2947e-05 | 6.4022e-06 | -2.7838e-07 |
| 10 | 44.8065 | -0.018236 | 0.0051634 | -0.0014809 | 0.00026597 | -3.6778e-05 | 4.4147e-06 | -4.719e-07 | 3.7399e-08 | -1.3843e-09 |
| 11 | -99 | -0.020661 | 0.0052106 | -0.0010365 | 0.00014379 | -1.4081e-05 | 9.8566e-07 | -4.9622e-08 | 1.8284e-09 | -3.9572e-11 |
| 12 | -3.5621 | -0.011112 | 0.00040636 | -3.7982e-05 | 1.9256e-05 | -5.9044e-06 | 7.8618e-07 | -5.49e-08 | 2.0704e-09 | -3.3732e-11 |
| 13 | 33.8538 | -0.0002441 | -0.0012428 | 0.00018995 | -2.4769e-06 | -3.043e-06 | 4.1541e-07 | -2.4588e-08 | 7.0386e-10 | -7.9547e-12 |
| 14 | -3.4244 | -0.019194 | 0.0030113 | -0.00022928 | 1.0973e-05 | -3.4911e-07 | 7.3559e-09 | -9.791e-11 | 7.3605e-13 | -2.3362e-15 |
| 15 | -99 | -0.011884 | 0.0015255 | -0.00011522 | 5.2411e-06 | -1.4029e-07 | 1.7532e-09 | 5.5105e-12 | -3.9265e-13 | 2.9892e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.03 | mm | 0.27 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 8.797 mm and the patent prints 9.03. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
