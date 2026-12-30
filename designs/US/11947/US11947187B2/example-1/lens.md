# Camera lens, 8 elements, 10.22 mm, f/2

- lens: US11947187B2/example-1
- source: US11947187B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.22
- f_number: 2
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 8 elements and 16 aspheric surfaces. The focal length is 10.22 mm at f/2, with a half field of
36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.3082 | air | 0 in the patent, stop |
| 2 | 3.0182 | 1.42 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 15.9114 | 0.054 | air | 2 in the patent, asphere |
| 4 | 17.917 | 0.331 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 6.1452 | 0.3917 | air | 4 in the patent, asphere |
| 6 | 10.7975 | 0.4319 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 11.0834 | 0.5246 | air | 6 in the patent, asphere |
| 8 | 27.0411 | 0.33 | 1.57 / 37.4 | 7 in the patent, element 4, asphere |
| 9 | 17.5492 | 0.1302 | air | 8 in the patent, asphere |
| 10 | 30.6838 | 0.4696 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 67.1011 | 0.9511 | air | 10 in the patent, asphere |
| 12 | 76.4143 | 0.4262 | 1.57 / 37.4 | 11 in the patent, element 6, asphere |
| 13 | -73.7919 | 0.8733 | air | 12 in the patent, asphere |
| 14 | 8.5876 | 0.501 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 18.7412 | 1.1727 | air | 14 in the patent, asphere |
| 16 | -4.4301 | 0.4 | 1.54 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 124.1378 | 0.5696 | air | 16 in the patent, asphere |
| 18 | infinity | 0.2184 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.9617 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0423 | 4.5851e-05 | -0.0002394 | 0.00010718 | 2.1059e-06 | -2.4747e-05 | 1.0727e-05 | -2.2287e-06 | 2.3669e-07 | -1.0842e-08 |
| 3 | 2.6911 | -0.0071609 | 0.0087354 | -0.0053334 | 0.0020314 | -0.00043079 | 3.8408e-05 | 1.618e-06 | -5.5936e-07 | 2.924e-08 |
| 4 | 13.4737 | -0.0059149 | 0.010199 | -0.0057476 | 0.0020222 | -0.00033646 | -1.0519e-06 | 8.7948e-06 | -1.1437e-06 | 4.5665e-08 |
| 5 | 1.4079 | -0.00080161 | 0.0070357 | -0.0061145 | 0.0051763 | -0.0029542 | 0.0011308 | -0.00026771 | 3.4983e-05 | -1.9183e-06 |
| 6 | 16.3763 | -0.0083568 | 0.0022012 | 0.00045865 | -0.00014354 | 7.4976e-05 | -9.4815e-06 | -1.1703e-06 | 7.8642e-08 | 3.4133e-08 |
| 7 | 12.7272 | -0.0083243 | 0.0015411 | 0.0012867 | -0.0015005 | 0.0013461 | -0.00069279 | 0.00020727 | -3.3568e-05 | 2.289e-06 |
| 8 | 48.1304 | -0.014189 | 0.0013846 | -0.0067206 | 0.0072887 | -0.0046742 | 0.0019294 | -0.00049322 | 7.0424e-05 | -4.312e-06 |
| 9 | 49.6997 | -0.022923 | 0.010518 | -0.012064 | 0.0077197 | -0.0035437 | 0.001206 | -0.0002721 | 3.4536e-05 | -1.8541e-06 |
| 10 | 35.4482 | -0.028914 | 0.011669 | -0.0066877 | 0.0024884 | -0.00085224 | 0.00031231 | -8.2011e-05 | 1.1144e-05 | -5.8701e-07 |
| 11 | 8.4467 | -0.024003 | 0.0067075 | -0.0034372 | 0.0014659 | -0.00051853 | 0.00013654 | -2.3892e-05 | 2.3545e-06 | -9.5191e-08 |
| 12 | -99 | -0.020231 | -0.0018305 | 0.0022508 | -0.0010486 | 0.00024225 | -2.71e-05 | 7.8963e-07 | 9.3664e-08 | -5.7884e-09 |
| 13 | -99 | -0.019212 | -0.0018536 | 0.0025297 | -0.0010207 | 0.00023317 | -3.115e-05 | 2.4265e-06 | -1.0289e-07 | 1.8472e-09 |
| 14 | 1.3461 | -0.0058686 | -0.0094358 | 0.0027931 | -0.00049543 | 5.7144e-05 | -4.0782e-06 | 1.727e-07 | -4.0203e-09 | 4.0594e-11 |
| 15 | 14.239 | 0.0068523 | -0.010919 | 0.0029728 | -0.00050651 | 5.8223e-05 | -4.3646e-06 | 2.0164e-07 | -5.1817e-09 | 5.6485e-11 |
| 16 | -1.1934 | -0.0065086 | 0.001108 | -1.5617e-05 | -5.9799e-06 | 5.5865e-07 | -2.4835e-08 | 6.2847e-10 | -8.7141e-12 | 5.1575e-14 |
| 17 | -97.9123 | -0.015155 | 0.0025231 | -0.00025834 | 1.6903e-05 | -7.2945e-07 | 2.0869e-08 | -3.8521e-10 | 4.1739e-12 | -2.0027e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.22 | mm | 0.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 10.05 mm and the patent prints 10.22. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
