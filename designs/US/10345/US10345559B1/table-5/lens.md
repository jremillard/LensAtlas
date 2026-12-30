# Miniature camera lens, 6 elements, 4.311 mm, f/2.2

- lens: US10345559B1/table-5
- source: US10345559B1
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.311
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.311 mm at f/2.2.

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
| 1 | 1.842 | 0.448 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.278 | 0.045 | air | asphere |
| 3 | 4.798 | 0.233 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.781 | 0.435 | air | asphere |
| 5 | 9.881 | 0.671 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.498 | 0.277 | air | asphere |
| 7 | -4.460 | 0.3 | 1.9020 / 25.10 | element 4, asphere |
| 8 | -10.053 | 0.29 | air | asphere |
| 9 | 2.482 | 0.572 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -124.806 | 0.95 | air | asphere |
| 11 | -1.491 | 0.28 | 1.7130 / 53.87 | element 6, asphere |
| 12 | -11.209 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.48835 | 2.3001E-03 | -2.1017E-03 | -3.4814E-02 | -5.3234E-03 | 7.1023E-03 | 2.5191E-02 | -2.7473E-02 |
| 2 | -4.2628 | -1.4336E-01 | 1.101E-01 | -3.1525E-02 | -3.6077E-02 | 1.1933E-02 | 1.2125E-02 | -1.8397E-02 |
| 3 | 14.104 | -1.5877E-01 | 1.7946E-01 | -4.8542E-02 | -1.569E-02 | 8.7267E-03 | 2.7255E-03 | -1.4718E-02 |
| 4 | 4.8068 | -4.4214E-02 | 8.2098E-02 | -4.4079E-02 | 1.3369E-02 | -1.8176E-02 | 5.1662E-02 | -4.4362E-02 |
| 5 | 0 | -5.2603E-02 | -1.0595E-02 | -1.428E-02 | -2.2012E-02 | 2.2496E-02 | -2.487E-02 | 1.5635E-02 |
| 6 | -6.0441 | -6.7935E-02 | -3.1993E-02 | 1.4245E-03 | 4.9452E-03 | -1.2893E-02 | 8.396E-03 | -2.3331E-03 |
| 7 | -55.095 | -1.2804E-01 | 7.3298E-02 | -1.2467E-02 | -1.5709E-04 | 2.2389E-03 | -1.3493E-03 | 2.1681E-04 |
| 8 | -39.332 | -1.2095E-01 | 5.9328E-02 | -1.7639E-03 | -2.1673E-03 | -2.4789E-04 | 1.3846E-04 | -8.2925E-06 |
| 9 | -7.1068 | -5.1451E-02 | 3.992E-03 | -2.0494E-03 | -1.166E-03 | 6.9146E-04 | -1.6694E-04 | 9.4746E-06 |
| 10 | 0 | 4.1383E-02 | -3.1695E-02 | 8.9767E-03 | -1.5627E-03 | 1.7684E-04 | -1.5601E-05 | 9.8472E-07 |
| 11 | -1.3616 | 2.1653E-02 | -1.5331E-02 | 5.876E-03 | -9.8375E-04 | 9.0221E-05 | -4.246E-06 | 4.826E-08 |
| 12 | -31.325 | 5.284E-03 | -8.105E-03 | 2.7011E-03 | -5.0737E-04 | 5.2842E-05 | -2.6894E-06 | 5.1921E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.311 | mm | 0.0172 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
