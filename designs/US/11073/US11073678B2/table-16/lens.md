# Wide-angle lens, 4 elements, 2.13 mm

- lens: US11073678B2/table-16
- source: US11073678B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- half_field_deg: 48.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.13 mm, with a half field of 48.9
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
- Half field: 48.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.2344 | 0.5077 | 1.64 / 23.5 | element 1, asphere |
| 2 | -3.4064 | 0.6866 | air | asphere |
| 3 | infinity | 0.282 | air | stop |
| 4 | 23.8790 | 0.6227 | 1.55 / 56.1 | element 2, asphere |
| 5 | -7.5563 | 0.238 | air | asphere |
| 6 | -2.6138 | 0.6585 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.7911 | 0.05 | air | asphere |
| 8 | 1.0171 | 0.3861 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.5717 | 0.4853 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.1958 | 6.3257E-02 | -2.6301E-02 | 6.7312E-03 | -9.3218E-04 | 5.2983E-05 | 0 |
| 2 | -26.8144 | 4.0653E-02 | -2.9695E-02 | 1.273E-02 | -3.0652E-03 | 3.7728E-04 | -1.7992E-05 |
| 4 | 20.3667 | -8.4259E-02 | -4.5761E-01 | 1.8444E+00 | -4.1777E+00 | 4.8146E+00 | -2.2954E+00 |
| 5 | 0 | 4.1887E-02 | -2.2822E-01 | 0 | 0 | 0 | 0 |
| 6 | 0 | 4.2477E-01 | -6.017E-01 | 6.3585E-01 | -4.9393E-01 | 2.0314E-01 | -3.135E-02 |
| 7 | -2.1632 | 1.3979E-01 | -3.7441E-01 | 5.1673E-01 | -3.2174E-01 | 9.4214E-02 | -1.0195E-02 |
| 8 | -1.8868 | -3.1395E-01 | 1.34E-01 | -5.4149E-02 | 1.8009E-02 | -3.0483E-03 | 1.8764E-04 |
| 9 | -3.0908 | -1.6191E-01 | 6.3041E-02 | -1.8531E-02 | 3.3692E-03 | -3.7879E-04 | 2.44E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.0225 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.9 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.134 mm and the rays meet; with
  the printed ones it is 2.113 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
