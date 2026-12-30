# Miniature camera lens, 4 elements, 2.1 mm

- lens: US11073678B2/table-7
- source: US11073678B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- half_field_deg: 49.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm, with a half field of 49.74
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.1038 | 0.499 | 1.67 / 20.4 | element 1, asphere |
| 2 | -3.6577 | 0.7129 | air | asphere |
| 3 | infinity | 0.2963 | air | stop |
| 4 | 20.2277 | 0.6709 | 1.55 / 56.1 | element 2, asphere |
| 5 | -65.9211 | 0.2207 | air | asphere |
| 6 | 20.4767 | 0.8272 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.7493 | 0.05 | air | asphere |
| 8 | 1.1449 | 0.3527 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.5032 | 0.4899 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.5703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.369 | 6.3895E-02 | -2.4233E-02 | 5.7814E-03 | -7.6857E-04 | 4.2869E-05 | 0 |
| 2 | -20.0041 | 6.1902E-02 | -4.0619E-02 | 1.6464E-02 | -3.9409E-03 | 5.0165E-04 | -2.5697E-05 |
| 4 | 20.3667 | -1.7268E-01 | 1.1029E-01 | -2.189E-01 | -4.0444E-01 | 1.2297E+00 | -8.324E-01 |
| 5 | 7.9284 | -1.0403E-01 | -8.7921E-02 | -1.7452E-01 | 3.3753E-01 | -3.2644E-01 | 1.1469E-01 |
| 6 | 0 | 2.1553E-01 | -3.2842E-01 | 3.159E-01 | -1.9548E-01 | 6.1821E-02 | -7.418E-03 |
| 7 | -4.177 | -1.4164E-02 | -1.276E-02 | 9.3298E-02 | -5.2513E-02 | 7.7806E-03 | 2.1718E-04 |
| 8 | -1.3472 | -3.8102E-01 | 1.7702E-01 | -9.9093E-02 | 4.9892E-02 | -1.2889E-02 | 1.2491E-03 |
| 9 | -3.1844 | -1.6447E-01 | 6.4192E-02 | -1.6176E-02 | 1.8627E-03 | 1.8658E-05 | -1.559E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.029 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.74 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.101 mm and the rays meet; with the printed ones it is
  2.077 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
