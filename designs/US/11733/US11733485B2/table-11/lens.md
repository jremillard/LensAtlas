# Miniature camera lens, 4 elements, 1.74 mm, f/1.02

- lens: US11733485B2/table-11
- source: US11733485B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.74
- f_number: 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.74 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.3669 from surface 1.
- Stop: surface 5.
- F-number 1.02 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3988 | 0.748 | 1.54 / 56.1 | element 1, asphere |
| 2 | -1.5194 | 0.03 | air | asphere |
| 3 | -10.9679 | 0.28 | 1.66 / 20.4 | element 2, asphere |
| 4 | 3.7565 | 0.0721 | air | asphere |
| 5 | infinity | 0.2667 | air | stop |
| 6 | -0.4710 | 0.29 | 1.66 / 20.4 | element 3, asphere |
| 7 | -0.8474 | 0.03 | air | asphere |
| 8 | 0.5919 | 0.6512 | 1.54 / 56.1 | element 4, asphere |
| 9 | 0.9058 | 0.6668 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 2.6851 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -8.2519 | 2.71E-01 | -5.3536E-01 | -2.0756E-01 | 1.9862E+00 | -4.4221E+00 | 3.0522E+00 | 0 | 0 |
| 2 | -5.3379 | -8.0398E-02 | -1.4886E-01 | 6.5145E-01 | -1.9584E+00 | 2.2484E+00 | -7.4639E-01 | 0 | 0 |
| 3 | 30 | -3.3156E-01 | 6.2645E-01 | 1.2284E+00 | -4.4176E+00 | 3.6678E+00 | 3.8441E-01 | 0 | 0 |
| 4 | -1.4813 | -5.2632E-01 | 9.5407E-01 | 2.4471E-01 | 4.3118E-01 | -1.0648E+01 | 1.2094E+01 | 0 | 0 |
| 6 | -4.119 | 5.6177E-03 | -7.9333E-01 | 8.9425E+00 | -3.1963E+01 | 5.145E+01 | -3.5048E+01 | 0 | 0 |
| 7 | -5.7814 | -2.9589E-01 | 8.4058E-01 | 5.2277E-01 | -5.6305E+00 | 9.8272E+00 | -5.6687E+00 | 0 | 0 |
| 8 | -3.4582 | 1.091E-01 | 1.9773E-01 | -1.5261E+00 | 3.759E+00 | -5.7303E+00 | 5.4046E+00 | -2.7843E+00 | 5.7781E-01 |
| 9 | -1.5836 | -2.6685E-01 | 8.411E-01 | -2.193E+00 | 3.3366E+00 | -3.0086E+00 | 1.4143E+00 | -1.4308E-01 | -9.5834E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.0274 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.661 for 1.66 / 20.4 the focal length is 1.74 mm and the rays meet; with the printed ones it is
  1.761 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The patent prints two F-numbers: 3.7 at the image for this near object, and 1.02 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
