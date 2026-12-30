# Miniature camera lens, 6 elements, 6.45 mm

- lens: US11650398B2/table-16
- source: US11650398B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.45
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.45 mm, with a half field of 28.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8245 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.5260 | 0.12 | air | asphere |
| 3 | 2.1262 | 0.7975 | 1.55 / 56.1 | element 2, asphere |
| 4 | 13.4777 | 0.0533 | air | asphere |
| 5 | 8.1230 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 2.9789 | 0.2262 | air | asphere |
| 7 | infinity | 0.292 | air |  |
| 8 | 28.6145 | 0.32 | 1.55 / 56.1 | element 4, asphere |
| 9 | 19.7433 | 0.7916 | air | asphere |
| 10 | -7.9978 | 0.4335 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.2273 | 0.5934 | air | asphere |
| 12 | 10.6241 | 0.6431 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.8468 | 1.1308 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.7212E-03 | -8.0482E-04 | -6.6648E-03 | 1.2648E-02 | -8.4663E-03 | 1.3901E-03 | 1.0479E-03 | -5.3617E-04 | 7.2953E-05 |
| 2 | 0 | 2.4737E-03 | -2.2273E-02 | 1.968E-02 | 1.2842E-02 | -3.5611E-02 | 2.787E-02 | -1.069E-02 | 2.019E-03 | -1.4842E-04 |
| 3 | -0.1235 | 9.9697E-03 | -1.9809E-02 | 1.4793E-02 | 2.9977E-02 | -7.6564E-02 | 7.6174E-02 | -4.1892E-02 | 1.2593E-02 | -1.6239E-03 |
| 4 | -9.9558 | -3.8795E-02 | 5.693E-02 | -6.5493E-02 | 1.2463E-01 | -2.3876E-01 | 2.6107E-01 | -1.5559E-01 | 4.8196E-02 | -6.1683E-03 |
| 5 | 22.6352 | -3.3208E-02 | 5.1395E-02 | 3.1094E-02 | -1.3336E-01 | 1.3864E-01 | -6.7039E-02 | 1.5715E-02 | -1.6777E-03 | 0 |
| 6 | 3.4996 | -5.3102E-03 | 2.8562E-02 | -6.3867E-03 | 2.9058E-02 | -8.1788E-02 | 5.4409E-02 | 7.0812E-02 | -1.0297E-01 | 3.4993E-02 |
| 8 | -96.5757 | -6.2708E-02 | -1.7318E-02 | 1.0102E-01 | -2.6409E-01 | 4.9711E-01 | -5.905E-01 | 4.342E-01 | -1.7504E-01 | 2.91E-02 |
| 9 | 58.3209 | -5.6125E-02 | -3.1456E-02 | 1.2018E-01 | -2.7987E-01 | 4.3603E-01 | -4.2043E-01 | 2.4564E-01 | -7.8471E-02 | 1.0426E-02 |
| 10 | 19.9 | 1.6675E-02 | -5.8633E-02 | 7.9544E-02 | -1.0752E-01 | 9.0873E-02 | -4.9619E-02 | 1.6372E-02 | -2.8798E-03 | 2.0532E-04 |
| 11 | 0 | 1.4492E-02 | -2.8145E-02 | 2.5315E-02 | -2.3283E-02 | 1.1665E-02 | -3.6495E-03 | 7.1326E-04 | -7.7265E-05 | 3.4741E-06 |
| 12 | 23.5909 | -1.0338E-01 | 2.3818E-02 | -3.4504E-03 | 5.172E-04 | -7.0061E-04 | 2.6377E-04 | -4.0412E-05 | 2.8143E-06 | -7.4276E-08 |
| 13 | -2.9317 | -9.5773E-02 | 3.3241E-02 | -9.641E-03 | 1.934E-03 | -2.6526E-04 | 2.2899E-05 | -1.139E-06 | 2.8857E-08 | -2.7425E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.45 | mm | 0.0883 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.453 mm and the rays meet; with the printed ones it is
  6.371 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
