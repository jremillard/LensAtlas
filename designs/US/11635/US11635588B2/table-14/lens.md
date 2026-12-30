# Miniature camera lens, 6 elements, 4.59 mm, f/1.82

- lens: US11635588B2/table-14
- source: US11635588B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: 1.82
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.59 mm at f/1.82, with a
half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5775 behind surface 1, as printed in the patent.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5979 | 0.8129 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.0658 | 0.1278 | air | asphere |
| 3 | 19.3315 | 0.25 | 1.67 / 20.4 | element 2, asphere |
| 4 | 6.3815 | 0.2288 | air | asphere |
| 5 | 11.2510 | 0.2883 | 1.55 / 56.1 | element 3, asphere |
| 6 | 10.9240 | 0.1697 | air | asphere |
| 7 | 27.4219 | 0.284 | 1.65 / 23.5 | element 4, asphere |
| 8 | 500.0000 | 0.4977 | air | asphere |
| 9 | -269.4782 | 0.6197 | 1.67 / 20.4 | element 5, asphere |
| 10 | 2294.4100 | 0.0648 | air | asphere |
| 11 | 3.1127 | 0.8463 | 1.64 / 55.7 | element 6, asphere |
| 12 | 1.8864 | 0.4538 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0034 | -4.6613E-03 | 3.1574E-02 | -9.2693E-02 | 1.6245E-01 | -1.6158E-01 | 8.0483E-02 | -9.2126E-03 | -7.491E-03 | 2.0411E-03 |
| 2 | 0 | -3.4566E-02 | 2.14E-02 | -1.4821E-01 | 4.8888E-01 | -9.5007E-01 | 1.1248E+00 | -8.0038E-01 | 3.142E-01 | -5.2251E-02 |
| 3 | 88.537 | -5.5682E-02 | 8.451E-02 | -2.9224E-01 | 1.0961E+00 | -2.3828E+00 | 3.1181E+00 | -2.4276E+00 | 1.0386E+00 | -1.8748E-01 |
| 4 | 5.1067 | -1.5452E-02 | 4.0582E-02 | 1.1906E-01 | -5.4519E-01 | 1.629E+00 | -2.9662E+00 | 3.239E+00 | -1.9458E+00 | 5.0575E-01 |
| 5 | 10.057 | -4.4173E-02 | -9.0054E-02 | 5.3359E-01 | -2.2941E+00 | 5.6898E+00 | -8.7595E+00 | 8.2175E+00 | -4.3226E+00 | 9.8458E-01 |
| 6 | -77.5063 | -6.0281E-02 | 6.0943E-02 | -1.4465E-01 | 2.4954E-02 | 3.6283E-01 | -8.0504E-01 | 8.1323E-01 | -4.179E-01 | 9.0098E-02 |
| 7 | 99 | -9.9294E-02 | -6.2648E-02 | 2.1062E-01 | -2.2809E-01 | -4.7032E-03 | 3.2048E-01 | -3.8784E-01 | 1.974E-01 | -3.8623E-02 |
| 8 | 99 | -5.4611E-02 | -1.7773E-01 | 4.6958E-01 | -7.094E-01 | 7.1353E-01 | -4.4067E-01 | 1.5696E-01 | -2.9325E-02 | 2.1942E-03 |
| 9 | -99 | 8.5548E-02 | -1.2193E-01 | -1.0925E-02 | 1.3136E-01 | -1.4811E-01 | 8.5623E-02 | -2.7695E-02 | 4.732E-03 | -3.3204E-04 |
| 10 | 99 | 1.0493E-01 | -1.262E-01 | 6.874E-02 | -2.4858E-02 | 5.8188E-03 | -7.7594E-04 | 3.919E-05 | 2.0423E-06 | -2.262E-07 |
| 11 | -0.7541 | -1.3171E-01 | 1.9733E-02 | 2.9705E-03 | -1.534E-03 | 2.6767E-04 | -2.6616E-05 | 1.5908E-06 | -5.2663E-08 | 7.2246E-10 |
| 12 | -1.0094 | -1.6627E-01 | 7.8757E-02 | -3.4375E-02 | 1.0635E-02 | -2.1603E-03 | 2.7905E-04 | -2.196E-05 | 9.5808E-07 | -1.7761E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0431 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 4.607 mm and the rays meet; with the printed ones it is
  4.554 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
