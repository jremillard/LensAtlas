# Wide-angle lens, 5 elements, 3.01 mm

- lens: US10921560B2/table-19
- source: US10921560B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.01 mm, with a half
field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1827 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4056 | 0.4287 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.5973 | 0.3787 | air | asphere |
| 3 | -5.6493 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 28.6692 | 0.0663 | air | asphere |
| 5 | infinity | 0.71 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.3780 | 0.1906 | air | asphere |
| 7 | -4.5722 | 0.4697 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9578 | 0.3696 | air | asphere |
| 9 | -1.8136 | 0.3398 | 1.55 / 56.1 | element 5, asphere |
| 10 | 1.3753 | 0.3938 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5329 | -3.1461E-02 | 6.2191E-01 | -5.8479E+00 | 3.3199E+01 | -1.1723E+02 | 2.5907E+02 | -3.4825E+02 | 2.6008E+02 | -8.3102E+01 |
| 2 | -67.8417 | 1.9245E-01 | -3.8999E-01 | -6.4027E-01 | 1.4954E+01 | -9.3745E+01 | 3.1411E+02 | -6.0414E+02 | 6.232E+02 | -2.6858E+02 |
| 3 | 39.6268 | -2.1945E-01 | 8.9703E-02 | -2.9893E+00 | 2.4536E+01 | -1.1703E+02 | 3.2417E+02 | -5.2664E+02 | 4.6163E+02 | -1.7116E+02 |
| 4 | 79.6637 | -1.3835E-02 | -1.4291E+00 | 7.3427E+00 | -2.3093E+01 | 4.7066E+01 | -6.0288E+01 | 4.6683E+01 | -2.0091E+01 | 3.7605E+00 |
| 5 | 99 | 1.2637E-01 | -1.7406E+00 | 7.4193E+00 | -2.0513E+01 | 3.7355E+01 | -4.2868E+01 | 2.9704E+01 | -1.1361E+01 | 1.8453E+00 |
| 6 | 0.8019 | 5.9016E-02 | -5.8087E-01 | 4.0162E-01 | 5.1855E-01 | -1.0927E+00 | 7.135E-01 | -1.5879E-01 | 0 | 0 |
| 7 | 9.3459 | 1.6915E-01 | -2.6477E-01 | -9.1663E-01 | 2.5985E+00 | -2.6114E+00 | 1.2674E+00 | -2.5628E-01 | -9.8423E-03 | 8.4397E-03 |
| 8 | -3.9959 | -1.2094E-04 | 1.8637E-01 | -9.2169E-01 | 1.5468E+00 | -1.242E+00 | 5.5358E-01 | -1.4195E-01 | 1.9783E-02 | -1.1716E-03 |
| 9 | -0.0698 | 2.4561E-01 | -9.3615E-01 | 1.684E+00 | -1.7554E+00 | 1.1276E+00 | -4.4706E-01 | 1.0665E-01 | -1.4081E-02 | 7.9432E-04 |
| 10 | -2.5417 | -3.066E-01 | 2.8577E-01 | -1.8491E-01 | 8.2619E-02 | -2.5807E-02 | 5.5585E-03 | -7.8538E-04 | 6.5123E-05 | -2.3858E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.0445 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 45 deg | 3.01 | mm | 0.0839 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 3.009 mm and the rays meet; with the printed ones it is
  2.972 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
