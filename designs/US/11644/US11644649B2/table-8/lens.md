# Miniature camera lens, 6 elements, 6.02 mm

- lens: US11644649B2/table-8
- source: US11644649B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.01 mm.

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
| 1 | 1.6775 | 0.9032 | 1.55 / 56.1 | element 1, asphere |
| 2 | -10.6966 | 0.03 | air | asphere |
| 3 | 8.2342 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.0234 | 0.2945 | air | asphere |
| 5 | infinity | 0.1049 | air | stop |
| 6 | 6.0392 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 3.3781 | 0.2798 | air | asphere |
| 8 | 3.5351 | 0.3037 | 1.65 / 23.5 | element 4, asphere |
| 9 | 12.2697 | 0.7091 | air | asphere |
| 10 | -2.9927 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 11 | -5.8166 | 1.2517 | air | asphere |
| 12 | -2.0323 | 0.2462 | 1.55 / 56.1 | element 6, asphere |
| 13 | -3.9253 | 0.3586 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.1783 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1876 | 6.1793E-03 | 8.3612E-04 | -1.1054E-04 | 5.4819E-06 | -1.3306E-07 | 1.5864E-09 | -7.4564E-12 |
| 2 | -120 | 4.3946E-02 | -4.9962E-02 | 9.9606E-02 | -1.0904E-01 | 6.57E-02 | -2.0805E-02 | 2.7351E-03 |
| 3 | 44.5838 | -6.5244E-02 | 1.3694E-01 | -1.0304E-01 | 1.0223E-01 | -1.2113E-01 | 7.835E-02 | -1.981E-02 |
| 4 | 1.94 | -1.1973E-01 | 2.7888E-01 | -2.2453E-01 | 1.707E-01 | 1.6046E-01 | -4.2749E-01 | 2.6023E-01 |
| 6 | 33.1802 | -1.2391E-01 | 4.1637E-01 | -4.3973E-01 | 4.1828E-01 | -3.4499E-01 | 1.4346E-01 | -1.7204E-02 |
| 7 | -11.0721 | -1.8418E-01 | 4.9232E-01 | -3.6984E-01 | -1.9097E-01 | 8.8618E-01 | -1.0998E+00 | 4.714E-01 |
| 8 | -20.5481 | -9.9483E-02 | 1.6716E-01 | -8.477E-02 | 2.8491E-01 | -5.3774E-01 | 4.9214E-01 | -1.9144E-01 |
| 9 | 93.1712 | -1.1272E-01 | 1.0707E-01 | -1.2696E-01 | 5.0067E-01 | -8.9995E-01 | 8.5042E-01 | -3.2151E-01 |
| 10 | 7.3977 | -2.0679E-01 | -5.7253E-03 | 1.3291E-01 | -2.7657E-01 | 3.4222E-01 | -2.4632E-01 | 6.6136E-02 |
| 11 | 17.7885 | -1.4384E-01 | 3.8333E-02 | 3.5941E-02 | -3.2789E-02 | 1.1353E-02 | -2.0541E-03 | 1.6561E-04 |
| 12 | -1.1125 | -3.9744E-02 | 8.1031E-03 | 1.5542E-03 | 7.6246E-04 | -5.2976E-04 | 8.8473E-05 | -4.746E-06 |
| 13 | -11.6798 | -8.8291E-02 | 2.0696E-02 | -4.0525E-03 | 5.9069E-04 | -3.9538E-05 | -8.8855E-08 | 8.0398E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.128 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 6.012 mm and the rays meet; with
  the printed ones it is 5.903 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
