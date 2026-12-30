# Miniature camera lens, 5 elements, 7.88 mm

- lens: US11029495B2/table-1
- source: US11029495B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 7.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.22.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7535 | 1.0035 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.1043 | 0.4091 | air | asphere |
| 3 | infinity | 0.0918 | air | stop |
| 4 | 27.8949 | 0.3 | 1.67 / 20.4 | element 2, asphere |
| 5 | 2.9142 | 0.7297 | air | asphere |
| 6 | 15.7018 | 0.3 | 1.55 / 56.1 | element 3, asphere |
| 7 | 14.1361 | 1.1714 | air | asphere |
| 8 | -18.8217 | 0.7365 | 1.67 / 20.4 | element 4, asphere |
| 9 | -4.3369 | 0.2173 | air | asphere |
| 10 | -2.2424 | 0.36 | 1.54 / 55.8 | element 5, asphere |
| 11 | -14.4088 | 1.4307 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0954 | -4.8962E-03 | -4.9012E-03 | 5.5928E-03 | -4.5256E-03 | -1.9745E-03 | 5.7671E-03 | -4.2334E-03 | 1.4092E-03 | -1.8616E-04 |
| 2 | -74.5808 | -1.081E-02 | 1.8089E-02 | -3.4203E-02 | 5.8716E-02 | -6.4742E-02 | 4.4847E-02 | -1.9053E-02 | 4.5431E-03 | -4.6873E-04 |
| 4 | -99 | -7.1771E-02 | 9.6127E-02 | 1.0776E-01 | -5.5149E-01 | 1.0994E+00 | -1.3476E+00 | 1.0136E+00 | -4.2566E-01 | 7.6128E-02 |
| 5 | 1.4376 | -5.3256E-02 | 2.5951E-01 | -8.0633E-01 | 3.499E+00 | -1.0157E+01 | 1.864E+01 | -2.0908E+01 | 1.3103E+01 | -3.5106E+00 |
| 6 | 92.7708 | -4.0028E-02 | 1.0687E-01 | -2.585E-01 | 9.7551E-01 | -2.3031E+00 | 3.2578E+00 | -2.7556E+00 | 1.2889E+00 | -2.5641E-01 |
| 7 | 95.7903 | -2.4698E-02 | 1.5449E-01 | -4.5482E-01 | 1.2306E+00 | -2.1663E+00 | 2.3982E+00 | -1.632E+00 | 6.2411E-01 | -1.0246E-01 |
| 8 | 84.56 | 1.1933E-02 | -5.8809E-02 | 9.2867E-02 | -8.432E-02 | 4.7333E-02 | -1.6437E-02 | 3.468E-03 | -4.1107E-04 | 2.112E-05 |
| 9 | 0.7092 | 6.8204E-02 | -1.5255E-01 | 1.5148E-01 | -9.3315E-02 | 3.6177E-02 | -8.548E-03 | 1.1872E-03 | -8.938E-05 | 2.8397E-06 |
| 10 | -0.3572 | 8.1896E-02 | -1.6082E-01 | 1.7353E-01 | -1.0894E-01 | 4.3988E-02 | -1.1401E-02 | 1.821E-03 | -1.6277E-04 | 6.2219E-06 |
| 11 | -99 | -4.0216E-02 | 2.7196E-02 | -1.3799E-02 | 7.907E-03 | -3.3696E-03 | 8.8016E-04 | -1.3542E-04 | 1.1363E-05 | -4.0217E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.88 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.8, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 7.885 mm and the rays meet; with the printed ones it is
  7.747 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
