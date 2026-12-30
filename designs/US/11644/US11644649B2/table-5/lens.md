# Miniature camera lens, 6 elements, 5.88 mm

- lens: US11644649B2/table-5
- source: US11644649B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6904 | 0.8162 | 1.55 / 56.1 | element 1, asphere |
| 2 | -31.3690 | 0.0307 | air | asphere |
| 3 | 8.1048 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.4778 | 0.2328 | air | asphere |
| 5 | infinity | 0.1906 | air | stop |
| 6 | 3.2006 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 2.5168 | 0.4084 | air | asphere |
| 8 | -16.5836 | 0.3312 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.4699 | 0.8422 | air | asphere |
| 10 | -3.0100 | 0.217 | 1.55 / 56.1 | element 5, asphere |
| 11 | -7.0314 | 0.8348 | air | asphere |
| 12 | -4.2187 | 0.2135 | 1.55 / 56.1 | element 6, asphere |
| 13 | 22.9826 | 0.6178 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.1249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0201 | -8.4393E-03 | 1.3731E-02 | -2.4261E-02 | 2.1755E-02 | -1.1896E-02 | 3.6046E-03 | -4.4607E-04 |
| 2 | 97.713 | -4.7433E-02 | 1.0747E-01 | -1.001E-01 | 7.262E-02 | -4.3307E-02 | 1.6063E-02 | -2.4856E-03 |
| 3 | -4.638 | -6.5162E-02 | 7.3091E-02 | 3.2666E-02 | -4.9413E-02 | 6.2046E-03 | 1.3994E-03 | 1.6088E-03 |
| 4 | -0.1535 | 8.8388E-03 | -2.3213E-01 | 1.2838E+00 | -3.2303E+00 | 5.0182E+00 | -4.2059E+00 | 1.4413E+00 |
| 6 | -0.386 | -5.6504E-02 | -3.9414E-02 | 3.8597E-01 | -2.9225E-01 | 2.541E-01 | -2.5592E-01 | 1.1155E-01 |
| 7 | 0.2742 | -6.4066E-02 | -1.5504E-01 | 9.1546E-01 | -1.7113E+00 | 2.4373E+00 | -1.9575E+00 | 6.7713E-01 |
| 8 | 96.4057 | -2.931E-02 | 3.0508E-02 | -2.3349E-01 | 6.0361E-01 | -6.8613E-01 | 4.1244E-01 | -1.0712E-01 |
| 9 | -1.1366 | -9.2641E-03 | -7.7007E-02 | 1.3347E-01 | -1.6499E-01 | 1.4442E-01 | -6.6491E-02 | 1.1892E-02 |
| 10 | 3.3582 | -6.4202E-02 | 1.8319E-01 | -1.3221E+00 | 2.4458E+00 | -2.1906E+00 | 9.6758E-01 | -1.671E-01 |
| 11 | 19.3121 | 1.1944E-01 | -3.6848E-01 | 3.2879E-01 | -1.3981E-01 | 2.771E-02 | -1.4204E-03 | -1.5485E-04 |
| 12 | -55.771 | 3.7005E-02 | -7.6181E-02 | 3.4597E-02 | -2.4934E-03 | -1.6659E-03 | 4.1643E-04 | -2.9745E-05 |
| 13 | 93.8415 | -1.5392E-02 | -2.6573E-02 | 4.9287E-03 | 3.2651E-03 | -1.1529E-03 | 1.2741E-04 | -4.7118E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.119 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.88 mm and the rays meet; with
  the printed ones it is 5.771 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
