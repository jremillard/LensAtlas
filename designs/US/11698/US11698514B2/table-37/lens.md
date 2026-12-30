# Miniature camera lens, 6 elements, 5.99 mm, f/2.19

- lens: US11698514B2/table-37
- source: US11698514B2
- example: Table 37, TABLE-US-00037 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.19
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.19, with a half field
of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7412 behind surface 1, as printed in the patent.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5240 | 1.1555 | 1.55 / 56.1 | element 1, asphere |
| 2 | -12.7481 | 0.1208 | air | asphere |
| 3 | -9.6437 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 3.8676 | 0.6032 | air | asphere |
| 5 | -5.8185 | 0.2666 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.8022 | 0.0536 | air | asphere |
| 7 | -6.6074 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.2620 | 0.5861 | air | asphere |
| 9 | -10.5036 | 0.2539 | 1.55 / 56.1 | element 5, asphere |
| 10 | 17.4262 | 0.4781 | air | asphere |
| 11 | -20.0000 | 0.6756 | 1.64 / 23.5 | element 6, asphere |
| 12 | -25.0000 | 0.0874 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5692 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3073 | 9.9287E-03 | -1.0432E-02 | 3.4218E-02 | -4.2234E-02 | 2.2188E-02 | 6.5032E-03 | -1.4369E-02 | 6.9181E-03 | -1.1891E-03 |
| 2 | 25.5162 | -9.3698E-03 | 1.2521E-01 | -3.1245E-01 | 5.83E-01 | -7.7601E-01 | 6.7797E-01 | -3.6599E-01 | 1.1005E-01 | -1.4006E-02 |
| 3 | -40.7049 | -1.0075E-01 | 3.1474E-01 | -5.4727E-01 | 7.2126E-01 | -7.3934E-01 | 5.5999E-01 | -2.8668E-01 | 8.7218E-02 | -1.1705E-02 |
| 4 | -70.236 | 3.2687E-02 | -6.1276E-03 | -1.7383E-02 | 2.8256E-01 | -1.0763E+00 | 1.894E+00 | -1.7908E+00 | 8.8322E-01 | -1.7968E-01 |
| 5 | -12.0527 | -7.9243E-02 | -2.6414E-01 | 2.8376E+00 | -1.5853E+01 | 4.9993E+01 | -9.7733E+01 | 1.1515E+02 | -7.4765E+01 | 2.0532E+01 |
| 6 | -80.9933 | -4.9353E-01 | 2.5116E+00 | -8.6382E+00 | 2.1565E+01 | -3.8077E+01 | 4.5258E+01 | -3.481E+01 | 1.5815E+01 | -3.224E+00 |
| 7 | -46.166 | -3.9627E-01 | 1.4764E+00 | -3.9645E+00 | 6.9696E+00 | -4.7557E+00 | -5.6819E+00 | 1.3971E+01 | -1.0719E+01 | 3.0289E+00 |
| 8 | -17.756 | -2.8207E-01 | 7.8352E-01 | -2.2224E+00 | 5.5853E+00 | -9.629E+00 | 1.1024E+01 | -8.0553E+00 | 3.3745E+00 | -6.1147E-01 |
| 9 | 0 | -4.4976E-03 | -2.7501E-02 | 6.7876E-02 | -1.3775E-01 | 1.9499E-01 | -1.519E-01 | 6.4175E-02 | -1.3925E-02 | 1.2196E-03 |
| 10 | 0 | -1.5928E-03 | 1.1158E-02 | -3.8284E-02 | 4.8897E-02 | -4.0118E-02 | 2.3163E-02 | -8.7563E-03 | 1.8575E-03 | -1.6382E-04 |
| 11 | -18.9529 | -4.7248E-02 | 3.061E-02 | 8.1571E-04 | -1.2172E-02 | 7.5898E-03 | -2.3291E-03 | 3.9614E-04 | -3.5568E-05 | 1.3151E-06 |
| 12 | 0 | -7.8521E-02 | 4.5765E-02 | -3.2076E-02 | 2.0736E-02 | -1.0044E-02 | 3.1854E-03 | -6.1998E-04 | 6.706E-05 | -3.0394E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.214 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.959 mm
  and the rays meet; with the printed ones it is 5.791 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
