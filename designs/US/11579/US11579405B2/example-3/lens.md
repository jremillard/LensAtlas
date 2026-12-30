# Miniature camera lens, 7 elements, 8.9 mm, f/2

- lens: US11579405B2/example-3
- source: US11579405B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9
- f_number: 2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 8.9 mm at f/2, with a half
field of 41.5 degrees.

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
| 1 | infinity | -0.9299 | air | 0 in the patent, stop |
| 2 | 3.1018 | 1.0689 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 13.0542 | 0.2503 | air | 2 in the patent, asphere |
| 4 | 18.5734 | 0.4278 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 7.1961 | 0.3969 | air | 4 in the patent, asphere |
| 6 | 14.6301 | 0.4037 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 20.6034 | 0.44 | air | 6 in the patent, asphere |
| 8 | -619.8996 | 0.4493 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 38.5393 | 0.6734 | air | 8 in the patent, asphere |
| 10 | 20.6011 | 0.7798 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 13.9294 | 0.7308 | air | 10 in the patent, asphere |
| 12 | 5.0512 | 0.9721 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 200 | 1.7652 | air | 12 in the patent, asphere |
| 14 | -4.4234 | 0.6261 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 11.4279 | 0.5054 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.293 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -4.7168 | 0.020178 | -0.0024848 | 0.00035211 | 0.0001697 | -0.00015382 | 5.9226e-05 | -1.2895e-05 | 1.5276e-06 | -7.8036e-08 |
| 3 | 16.9106 | -0.0015794 | 0.00083893 | -0.0010319 | 0.00086824 | -0.00046866 | 0.00015686 | -3.1587e-05 | 3.4998e-06 | -1.6553e-07 |
| 4 | 56.7243 | -0.00019156 | 0.001339 | -0.00041114 | 0.00028826 | -0.0001706 | 7.1024e-05 | -1.743e-05 | 2.284e-06 | -1.2357e-07 |
| 5 | 4.9397 | 0.00093756 | 0.0021161 | -0.00091988 | 0.00075324 | -0.00034745 | 9.033e-05 | -5.0279e-06 | -2.3619e-06 | 3.8098e-07 |
| 6 | 52.6657 | -0.0070412 | 0.00017767 | 7.6077e-05 | -0.00040482 | 0.00038257 | -0.00019522 | 5.6408e-05 | -8.569e-06 | 5.1035e-07 |
| 7 | 99 | -0.007552 | 0.0015917 | -0.0017856 | 0.0013012 | -0.00068028 | 0.00023568 | -5.4214e-05 | 7.531e-06 | -4.993e-07 |
| 8 | -99 | -0.020153 | 0.0029446 | -0.0041027 | 0.0035323 | -0.0021582 | 0.00086421 | -0.00021635 | 3.0506e-05 | -1.8404e-06 |
| 9 | 99 | -0.019924 | 0.0048085 | -0.004453 | 0.0028767 | -0.0012871 | 0.00038095 | -7.0509e-05 | 7.3934e-06 | -3.3104e-07 |
| 10 | 37.9902 | -0.015918 | 0.004354 | -0.0010933 | 0.0001168 | 7.2197e-06 | -4.2831e-06 | 5.9156e-07 | -3.5782e-08 | 7.8634e-10 |
| 11 | -95.7248 | -0.019088 | 0.0047314 | -0.00087146 | 0.00010046 | -6.2281e-06 | 1.7674e-08 | 2.6578e-08 | -1.6491e-09 | 3.1629e-11 |
| 12 | -3.9879 | -0.0098383 | 0.0003641 | 7.8161e-05 | -2.2333e-05 | 2.4319e-06 | -1.8689e-07 | 1.0716e-08 | -3.5589e-10 | 4.7974e-12 |
| 13 | 64.0265 | 0.001058 | -0.0016704 | 0.00035484 | -3.908e-05 | 2.1778e-06 | -5.093e-08 | -2.1473e-10 | 2.8544e-11 | -3.1178e-13 |
| 14 | -4.7457 | -0.019934 | 0.0030637 | -0.00022882 | 1.0558e-05 | -3.186e-07 | 6.295e-09 | -7.813e-11 | 5.4851e-13 | -1.6445e-15 |
| 15 | -99 | -0.01123 | 0.0013962 | -9.4175e-05 | 3.273e-06 | -3.3982e-08 | -1.5735e-09 | 6.4061e-11 | -9.2108e-13 | 4.847e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9 | mm | 0.27 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 8.668 mm and the patent prints 8.90. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
