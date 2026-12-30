# Miniature camera lens, 6 elements, 7.01 mm

- lens: US11650398B2/table-13
- source: US11650398B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.01
- half_field_deg: 26.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 7.01 mm, with a half field of 26.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8047 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.6845 | 0.12 | air | asphere |
| 3 | 2.2296 | 0.777 | 1.55 / 56.1 | element 2, asphere |
| 4 | 13.8439 | 0.0443 | air | asphere |
| 5 | 8.1665 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.0095 | 0.27 | air | asphere |
| 7 | infinity | 0.2981 | air |  |
| 8 | 60.7511 | 0.3259 | 1.55 / 56.1 | element 4, asphere |
| 9 | 17.9187 | 0.9168 | air | asphere |
| 10 | -7.4787 | 0.4367 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.0639 | 0.5811 | air | asphere |
| 12 | 11.1590 | 0.5535 | 1.55 / 56.1 | element 6, asphere |
| 13 | 3.0414 | 1.4325 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.2808E-03 | -4.3537E-03 | 8.5235E-03 | -1.2219E-02 | 1.1225E-02 | -5.8216E-03 | 1.5905E-03 | -1.9434E-04 | 5.1391E-06 |
| 2 | 0 | -6.0718E-04 | -1.2776E-02 | 2.596E-02 | -3.7383E-02 | 3.9561E-02 | -2.6405E-02 | 1.0237E-02 | -2.1038E-03 | 1.766E-04 |
| 3 | -0.1459 | 5.9223E-03 | 1.7295E-04 | -2.3466E-02 | 6.9152E-02 | -1.0295E-01 | 9.0761E-02 | -4.8273E-02 | 1.4121E-02 | -1.7351E-03 |
| 4 | -0.3211 | -3.8389E-02 | 3.2841E-02 | 6.8138E-02 | -2.2366E-01 | 2.8443E-01 | -2.0856E-01 | 9.1957E-02 | -2.2522E-02 | 2.3157E-03 |
| 5 | 24.2732 | -3.1419E-02 | 3.8835E-02 | 8.2266E-02 | -2.4948E-01 | 2.9497E-01 | -1.8848E-01 | 6.5416E-02 | -9.8511E-03 | 0 |
| 6 | 3.4376 | -1.5364E-04 | 8.4578E-03 | 1.1793E-02 | 1.5121E-01 | -6.4374E-01 | 1.1422E+00 | -1.0593E+00 | 5.1285E-01 | -1.031E-01 |
| 8 | -99 | -5.9056E-02 | -6.291E-02 | 3.0069E-01 | -7.5776E-01 | 1.2476E+00 | -1.2941E+00 | 8.2659E-01 | -2.9279E-01 | 4.3473E-02 |
| 9 | 82.0785 | -5.4051E-02 | -7.4321E-02 | 2.9373E-01 | -6.6321E-01 | 9.6102E-01 | -8.6757E-01 | 4.7422E-01 | -1.4226E-01 | 1.7848E-02 |
| 10 | 18.3382 | 1.9342E-02 | -6.5206E-02 | 8.4876E-02 | -1.1121E-01 | 9.4608E-02 | -5.2068E-02 | 1.7218E-02 | -3.0264E-03 | 2.1545E-04 |
| 11 | 0 | 2.1785E-02 | -3.7261E-02 | 2.8105E-02 | -2.238E-02 | 1.0947E-02 | -3.5595E-03 | 7.3747E-04 | -8.4167E-05 | 3.9414E-06 |
| 12 | 27.1947 | -1.0071E-01 | 2.1119E-02 | -4.7803E-03 | 2.5968E-03 | -1.8017E-03 | 5.4528E-04 | -7.7692E-05 | 5.2855E-06 | -1.3925E-07 |
| 13 | -2.6073 | -1.0288E-01 | 3.4786E-02 | -1.0151E-02 | 2.1048E-03 | -3.1191E-04 | 3.006E-05 | -1.7014E-06 | 5.0136E-08 | -5.7989E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.01 | mm | 0.0968 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 7.013 mm and the rays meet; with the printed ones it is
  6.923 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
