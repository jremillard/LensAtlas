# Miniature camera lens, 6 elements, 4.298 mm, f/2.2

- lens: US10429610B2/table-5
- source: US10429610B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.298
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.298 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.967 | 0.446 | 1.7130 / 53.87 | element 1, asphere |
| 2 | 7.002 | 0.049 | air | asphere |
| 3 | 6.767 | 0.253 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.210 | 0.382 | air | asphere |
| 5 | -20.812 | 0.739 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.350 | 0.329 | air | asphere |
| 7 | -3.553 | 0.3 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -11.988 | 0.318 | air | asphere |
| 9 | 3.730 | 0.524 | 1.7410 / 52.64 | element 5, asphere |
| 10 | -24.794 | 0.842 | air | asphere |
| 11 | -1.508 | 0.253 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -9.747 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.54758 | 1.0688E-03 | -6.7911E-03 | -2.2719E-02 | -3.0922E-03 | -8.8322E-03 | 7.0878E-03 | -9.1276E-03 |
| 2 | 13.221 | -1.2802E-01 | 8.6096E-02 | -3.8063E-02 | -3.3803E-02 | 9.1383E-03 | 4.4829E-03 | -3.8983E-03 |
| 3 | 30.251 | -1.4948E-01 | 1.9441E-01 | -5.8376E-02 | -2.636E-02 | 8.4456E-03 | 1.231E-02 | -7.5224E-03 |
| 4 | 5.6783 | -3.2006E-02 | 7.4453E-02 | -2.46E-02 | 1.8834E-02 | -3.4823E-02 | 4.1816E-02 | -1.8035E-02 |
| 5 | 0 | -6.4834E-02 | -1.4389E-02 | -1.4671E-02 | -1.1134E-02 | 3.5598E-02 | -1.7506E-02 | 1.8497E-02 |
| 6 | -29.538 | -7.854E-02 | -1.7887E-02 | 1.1642E-02 | 6.4964E-03 | -1.3429E-02 | 9.2039E-03 | -1.0794E-03 |
| 7 | -33.653 | -1.239E-01 | 7.1452E-02 | -1.384E-02 | -2.8103E-04 | 2.525E-03 | -1.2736E-03 | 1.1073E-04 |
| 8 | -24.442 | -1.2003E-01 | 5.9973E-02 | -1.2786E-03 | -2.1424E-03 | -3.2468E-04 | 1.1314E-04 | -1.6961E-06 |
| 9 | -2.0973 | -6.2094E-02 | 1.1198E-03 | 4.5414E-04 | -9.4257E-04 | 5.9386E-04 | -1.9157E-04 | 1.9062E-05 |
| 10 | 0 | 2.1893E-02 | -2.8054E-02 | 8.9453E-03 | -1.5935E-03 | 1.6831E-04 | -1.6467E-05 | 1.1651E-06 |
| 11 | -1.7591 | 2.2223E-02 | -1.57E-02 | 5.8167E-03 | -9.9041E-04 | 8.9635E-05 | -4.2322E-06 | 8.422E-08 |
| 12 | -13.029 | 4.8779E-03 | -8.2647E-03 | 2.6549E-03 | -5.1157E-04 | 5.2727E-05 | -2.6555E-06 | 5.9625E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.298 | mm | 0.0172 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
