# Miniature camera lens, 5 elements, 1.45 mm, f/2.25

- lens: US11733485B2/table-16
- source: US11733485B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.45
- f_number: 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.46 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.36 from surface 1.
- Stop: surface 5.
- F-number 2.25 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8443 | 0.2364 | 1.54 / 56.0 | element 1, asphere |
| 2 | 0.8351 | 0.025 | air | asphere |
| 3 | 0.5393 | 0.2699 | 1.54 / 56.0 | element 2, asphere |
| 4 | -1.2481 | 0.025 | air | asphere |
| 5 | infinity | 0.1709 | air | stop |
| 6 | -0.2435 | 0.2293 | 1.67 / 20.0 | element 3, asphere |
| 7 | -0.4104 | 0.025 | air | asphere |
| 8 | -3.5426 | 0.21 | 1.67 / 20.0 | element 4, asphere |
| 9 | -4.9240 | 0.0319 | air | asphere |
| 10 | -5.3758 | 0.2275 | 1.64 / 22.2 | element 5, asphere |
| 11 | -6.0488 | 2.3646 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.4531 | -6.5122E-01 | 4.3265E+01 | -2.8566E+03 | 1.0118E+05 | -2.2828E+06 | 3.2587E+07 | -2.8592E+08 | 1.4069E+09 | -2.9739E+09 |
| 2 | 1.017 | -1.5682E+01 | 2.1787E+02 | -6.4489E+03 | 1.7928E+05 | -3.4959E+06 | 4.4683E+07 | -3.564E+08 | 1.6068E+09 | -3.1256E+09 |
| 3 | -9.855 | -7.2375E+00 | 1.6024E+02 | -1.1253E+04 | 4.8559E+05 | -1.3136E+07 | 2.2499E+08 | -2.3692E+09 | 1.3988E+10 | -3.5453E+10 |
| 4 | 19.347 | -1.0175E+00 | -9.0767E+01 | 8.3427E+03 | -4.9451E+05 | 1.8436E+07 | -4.2531E+08 | 5.946E+09 | -4.6192E+10 | 1.5382E+11 |
| 6 | -0.3412 | 7.3133E+00 | 3.9442E+02 | -3.9898E+04 | 2.839E+06 | -1.2273E+08 | 3.2922E+09 | -5.3418E+10 | 4.8001E+11 | -1.8322E+12 |
| 7 | -14.0617 | -2.1613E+01 | 8.0492E+02 | -2.2444E+04 | 4.7759E+05 | -7.0397E+06 | 6.8974E+07 | -4.2656E+08 | 1.4996E+09 | -2.2757E+09 |
| 8 | 61.2396 | -2.8979E+00 | 9.673E+01 | -2.6505E+03 | 5.0354E+04 | -6.1504E+05 | 4.7248E+06 | -2.2042E+07 | 5.6876E+07 | -6.241E+07 |
| 9 | 7.0632 | 5.1296E-01 | -1.8025E+01 | 1.4788E+02 | 5.1207E+02 | -1.4598E+04 | 9.6429E+04 | -3.1827E+05 | 5.3872E+05 | -3.7507E+05 |
| 10 | 23.2508 | 1.0346E+00 | -3.1919E+01 | 3.362E+02 | -1.7931E+03 | 5.2544E+03 | -7.4415E+03 | 1.1525E+03 | 5.8843E+03 | 2.2881E+02 |
| 11 | 89.4672 | -9.536E-01 | -1.236E+00 | 2.759E+01 | -2.0155E+02 | 9.5698E+02 | -3.1086E+03 | 6.834E+03 | -9.0276E+03 | 5.4206E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.45 | mm | 0.039 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 56.0 the focal length is
  1.459 mm and the rays meet; with the printed ones it is 1.437 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The patent prints two F-numbers: 5.9 at the image for this near object, and 2.25 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
