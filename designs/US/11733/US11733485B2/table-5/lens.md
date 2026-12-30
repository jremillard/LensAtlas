# Miniature camera lens, 3 elements, 1.38 mm, f/2.92

- lens: US11733485B2/table-5
- source: US11733485B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.38
- f_number: 2.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 1.38 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.0009 from surface 1.
- Stop: surface 3.
- F-number 2.92 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5314 | 0.3094 | 1.54 / 56.0 | element 1, asphere |
| 2 | -1.1808 | 0.03 | air | asphere |
| 3 | infinity | 0.1635 | air | stop |
| 4 | -0.2479 | 0.232 | 1.67 / 20.0 | element 2, asphere |
| 5 | -0.4205 | 0.03 | air | asphere |
| 6 | -2.3188 | 0.288 | 1.66 / 20.8 | element 3, asphere |
| 7 | -3.6395 | 3.2516 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.355 | 6.0336E-01 | 7.8064E+01 | -8.6497E+03 | 4.7332E+05 | -1.5542E+07 | 3.0185E+08 | -3.285E+09 | 1.6981E+10 | -2.3641E+10 |
| 2 | 16.288 | -9.6291E-01 | -9.2608E+01 | 1.0699E+04 | -7.7189E+05 | 3.2943E+07 | -8.4171E+08 | 1.2582E+10 | -1.0063E+11 | 3.3109E+11 |
| 4 | -0.3165 | 7.3443E+00 | 1.6208E+02 | -2.1279E+04 | 2.0402E+06 | -1.1643E+08 | 4.1256E+09 | -8.8394E+10 | 1.0497E+12 | -5.3104E+12 |
| 5 | -6.3116 | -6.0684E+00 | 3.8863E+01 | 3.8033E+03 | -1.787E+05 | 4.4643E+06 | -6.722E+07 | 6.0986E+08 | -3.0364E+09 | 6.2865E+09 |
| 6 | 38.2532 | -1.913E+00 | -6.7653E+01 | 3.3692E+03 | -9.9623E+04 | 1.8834E+06 | -2.2616E+07 | 1.671E+08 | -6.8434E+08 | 1.1793E+09 |
| 7 | -75.7763 | -2.2222E+00 | 3.3439E+00 | 3.5268E+01 | -8.3014E+02 | 7.9425E+03 | -4.4111E+04 | 1.4226E+05 | -2.3756E+05 | 1.4479E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.0173 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 56.0 the focal length is
  1.391 mm and the rays meet; with the printed ones it is 1.368 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6.
- The patent prints two F-numbers: 9.5 at the image for this near object, and 2.92 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
