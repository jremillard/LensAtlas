# Miniature camera lens, 4 elements, 1.76 mm, f/1.01

- lens: US11733485B2/table-14
- source: US11733485B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.76
- f_number: 1.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.76 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.4688 from surface 1.
- Stop: surface 5.
- F-number 1.01 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2839 | 0.786 | 1.54 / 56.1 | element 1, asphere |
| 2 | -1.4398 | 0.03 | air | asphere |
| 3 | -1.8658 | 0.28 | 1.66 / 20.4 | element 2, asphere |
| 4 | -11.2227 | 0.03 | air | asphere |
| 5 | infinity | 0.2258 | air | stop |
| 6 | -0.5284 | 0.29 | 1.66 / 20.4 | element 3, asphere |
| 7 | -0.9175 | 0.03 | air | asphere |
| 8 | 0.5596 | 0.556 | 1.54 / 56.1 | element 4, asphere |
| 9 | 0.7358 | 0.6989 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 2.7934 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.8981 | 2.5863E-01 | -3.4361E-01 | -7.0717E-01 | 3.1851E+00 | -6.8448E+00 | 4.5494E+00 | 0 | 0 |
| 2 | -7.2355 | 5.5187E-01 | -3.8917E+00 | 8.7584E+00 | -9.4786E+00 | 4.0313E+00 | 7.4306E-02 | 0 | 0 |
| 3 | -17.2114 | 7.4444E-02 | -1.8975E+00 | 5.1715E+00 | -2.3454E+00 | -4.9471E+00 | 4.8943E+00 | 0 | 0 |
| 4 | -82.1997 | -5.1466E-01 | 1.9198E+00 | -4.0834E+00 | 1.2217E+01 | -1.9795E+01 | 1.0624E+01 | 0 | 0 |
| 6 | -5.3278 | -2.1968E-01 | 3.0234E+00 | -1.1097E+01 | 2.8743E+01 | -4.2513E+01 | 2.4901E+01 | 0 | 0 |
| 7 | -7.6711 | -4.2346E-01 | 2.9039E+00 | -8.719E+00 | 1.6732E+01 | -1.8248E+01 | 8.3072E+00 | 0 | 0 |
| 8 | -3.5931 | 3.8011E-01 | -1.0529E+00 | 2.1884E+00 | -5.0681E+00 | 9.5645E+00 | -1.2014E+01 | 8.5363E+00 | -2.5626E+00 |
| 9 | -1.7162 | -3.4124E-01 | 1.2911E+00 | -4.224E+00 | 8.3728E+00 | -1.0425E+01 | 7.7117E+00 | -2.9004E+00 | 3.583E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.0284 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.661 for 1.66 / 20.4 the focal length is 1.759 mm and the rays meet; with the printed ones it is
  1.782 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The patent prints two F-numbers: 3.7 at the image for this near object, and 1.01 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
