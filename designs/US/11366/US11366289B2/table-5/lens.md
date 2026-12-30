# Miniature camera lens, 7 elements, 5.14 mm, f/1.4

- lens: US11366289B2/table-5
- source: US11366289B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 1.4
- half_field_deg: 40.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.14 mm at f/1.4, with a
half field of 40.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2514 behind surface 1, as printed in the patent.
- F-number 1.4 (focal length divided by entrance pupil diameter).
- Half field: 40.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1656 | 0.3221 | 1.57 / 37.32 | element 1, asphere |
| 2 | 3.0828 | 0.1863 | air | asphere |
| 3 | 3.3308 | 0.8427 | 1.55 / 56.11 | element 2, asphere |
| 4 | -21.4175 | 0.05 | air | asphere |
| 5 | 2.9438 | 0.2808 | 1.68 / 19.25 | element 3, asphere |
| 6 | 2.0464 | 0.6331 | air | asphere |
| 7 | -2228.2708 | 0.9125 | 1.55 / 56.11 | element 4, asphere |
| 8 | -4.7413 | 0.2176 | air | asphere |
| 9 | -2.2173 | 0.4686 | 1.68 / 19.25 | element 5, asphere |
| 10 | -3.2753 | 0.1106 | air | asphere |
| 11 | 2.0304 | 0.6842 | 1.55 / 56.11 | element 6, asphere |
| 12 | 2.7531 | 1.0186 | air | asphere |
| 13 | 2.6704 | 0.5263 | 1.54 / 55.74 | element 7, asphere |
| 14 | 1.6880 | 0.4224 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.17 | filter or cover glass |
| 16 | infinity | 0.3941 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.7366 | -2.0884E-02 | 1.3456E-03 | -4.196E-03 | 3.8487E-03 | -2.3652E-03 | 8.1411E-04 | -1.3333E-04 | 7.3141E-06 | 2.0709E-07 |
| 2 | -0.5772 | -4.4945E-02 | 3.7863E-04 | -8.5044E-03 | 1.0357E-02 | -6.0697E-03 | 2.2632E-03 | -5.2248E-04 | 6.6661E-05 | -3.4462E-06 |
| 3 | 0.0738 | -2.0441E-02 | -9.0679E-03 | 3.0597E-03 | -3.5181E-03 | 3.9709E-03 | -1.8932E-03 | 4.5026E-04 | -5.5883E-05 | 3.1454E-06 |
| 4 | 78.096 | -4.1238E-03 | 3.9577E-03 | -1.5504E-02 | 1.2828E-02 | -4.9167E-03 | 6.6404E-04 | 1.2896E-04 | -5.4152E-05 | 5.2327E-06 |
| 5 | 0.0362 | -5.5354E-02 | 2.3074E-02 | -2.169E-02 | 1.4692E-02 | -5.3311E-03 | 5.1065E-04 | 2.735E-04 | -8.935E-05 | 8.0776E-06 |
| 6 | 0.0064 | -6.3329E-02 | 2.2512E-02 | -1.403E-02 | 5.5696E-03 | -1.962E-04 | -1.2096E-03 | 6.2426E-04 | -1.3229E-04 | 1.0541E-05 |
| 7 | -99 | -1.4395E-02 | 7.7279E-03 | -1.4287E-02 | 1.4774E-02 | -9.7727E-03 | 3.9725E-03 | -9.6541E-04 | 1.2285E-04 | -5.9981E-06 |
| 8 | -0.9086 | -3.1783E-02 | -3.407E-03 | 7.1454E-03 | -9.2314E-04 | -8.419E-04 | 1.4922E-04 | 7.6404E-05 | -2.7269E-05 | 2.4477E-06 |
| 9 | -0.949 | 4.4734E-02 | -6.1276E-02 | 5.9532E-02 | -2.9829E-02 | 8.6637E-03 | -1.4249E-03 | 1.1352E-04 | -1.4714E-06 | -2.2917E-07 |
| 10 | -0.6579 | -2.0401E-03 | -1.5896E-02 | 2.4895E-02 | -1.5795E-02 | 6.0155E-03 | -1.4577E-03 | 2.2326E-04 | -1.971E-05 | 7.5688E-07 |
| 11 | -1.4406 | -4.7527E-02 | 1.9479E-02 | -8.4552E-03 | 2.0962E-03 | -2.7785E-04 | 8.0258E-06 | 2.5487E-06 | -2.9604E-07 | 9.6968E-09 |
| 12 | -1.4117 | 4.6449E-03 | -6.6775E-03 | 1.0532E-03 | -1.5068E-05 | -2.1407E-05 | 4.1287E-06 | -3.9264E-07 | 1.9459E-08 | -3.9266E-10 |
| 13 | -0.9737 | -1.0291E-01 | 2.4255E-02 | -4.3262E-03 | 5.843E-04 | -4.3163E-05 | 2.0911E-07 | 1.9215E-07 | -1.1614E-08 | 2.1331E-10 |
| 14 | -0.9857 | -1.1409E-01 | 3.4444E-02 | -8.7443E-03 | 1.6562E-03 | -2.2471E-04 | 2.0658E-05 | -1.1998E-06 | 3.9347E-08 | -5.5228E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0752 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.535 for 1.54 /
  55.74, 1.546 for 1.55 / 56.11, 1.567 for 1.57 / 37.32, 1.678 for 1.68 / 19.25 the focal length is
  5.14 mm and the rays meet; with the printed ones it is 5.073 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
