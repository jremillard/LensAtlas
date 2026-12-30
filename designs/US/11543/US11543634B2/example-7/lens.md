# Miniature camera lens, 7 elements, 6.24 mm, f/1.87

- lens: US11543634B2/example-7
- source: US11543634B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 1.87
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.24 mm at f/1.87, with a
half field of 23.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8946 behind surface 1, as printed in the patent.
- F-number 1.87 (focal length divided by entrance pupil diameter).
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8620 | 1.1972 | 1.55 / 56.1 | element 1, asphere |
| 2 | 822.0895 | 0.0319 | air | asphere |
| 3 | 11.0665 | 0.2412 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1980 | 0.03 | air | asphere |
| 5 | 1.9208 | 0.2608 | 1.65 / 23.5 | element 3, asphere |
| 6 | 2.2078 | 0.3892 | air | asphere |
| 7 | 3.4900 | 0.2949 | 1.55 / 56.1 | element 4, asphere |
| 8 | 3.5100 | 0.5502 | air | asphere |
| 9 | -63.0000 | 0.3526 | 1.67 / 20.4 | element 5, asphere |
| 10 | -64.0000 | 0.5106 | air | asphere |
| 11 | 3.7412 | 0.3007 | 1.55 / 56.1 | element 6, asphere |
| 12 | 3.5943 | 0.5161 | air | asphere |
| 13 | -4.6030 | 0.4843 | 1.54 / 55.9 | element 7, asphere |
| 14 | 35.6997 | 0.392 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.2981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0085 | -1.6401E-03 | -2.0722E-03 | 2.3497E-03 | -1.9702E-03 | 2.9048E-04 | 6.0492E-04 | -4.8518E-04 | 1.4906E-04 | -1.7936E-05 |
| 2 | 99 | -6.3176E-02 | 1.5452E-01 | -2.2493E-01 | 2.2616E-01 | -1.5297E-01 | 6.7568E-02 | -1.8622E-02 | 2.8963E-03 | -1.9324E-04 |
| 3 | 37.9874 | -7.7659E-02 | 1.7061E-01 | -2.7166E-01 | 2.944E-01 | -2.0058E-01 | 8.3098E-02 | -1.9473E-02 | 2.1122E-03 | -4.1415E-05 |
| 4 | 0.6039 | -2.0781E-01 | 5.1613E-01 | -1.0804E+00 | 1.0033E+00 | -4.5655E-02 | -6.5632E-01 | 5.3237E-01 | -1.7509E-01 | 2.1355E-02 |
| 5 | -0.047 | -2.4173E-01 | 5.0474E-01 | -8.0422E-01 | 5.8578E-02 | 1.6206E+00 | -2.3463E+00 | 1.521E+00 | -4.8539E-01 | 6.1823E-02 |
| 6 | -1.9836 | -4.9084E-02 | 1.085E-01 | 4.9097E-02 | -5.8378E-01 | 1.352E+00 | -1.4987E+00 | 8.603E-01 | -2.313E-01 | 1.8942E-02 |
| 7 | -16.8912 | -1.3387E-02 | 2.3284E-02 | 1.8253E-01 | -6.1443E-01 | 1.2718E+00 | -1.5894E+00 | 1.1865E+00 | -4.8914E-01 | 8.6487E-02 |
| 8 | -5.7096 | -4.4438E-02 | 2.2246E-02 | 2.0691E-01 | -7.4328E-01 | 1.6305E+00 | -2.2533E+00 | 1.9226E+00 | -9.2608E-01 | 1.9408E-01 |
| 9 | 99 | -9.7218E-02 | -2.0857E-01 | 1.239E+00 | -4.1985E+00 | 8.6137E+00 | -1.1089E+01 | 8.7323E+00 | -3.8569E+00 | 7.3169E-01 |
| 10 | 99 | -1.4913E-01 | 6.713E-02 | 1.4035E-02 | -3.6665E-01 | 8.7424E-01 | -1.0788E+00 | 7.5855E-01 | -2.8972E-01 | 4.6919E-02 |
| 11 | -50.2248 | -2.0459E-01 | 1.5367E-01 | -4.4696E-01 | 7.3644E-01 | -8.366E-01 | 6.3763E-01 | -2.9418E-01 | 7.3215E-02 | -7.5192E-03 |
| 12 | -87.8996 | -1.2781E-01 | -3.2505E-02 | 7.3814E-02 | -1.0114E-01 | 8.5691E-02 | -3.6616E-02 | 7.6093E-03 | -6.2961E-04 | 1.9877E-06 |
| 13 | 2.5133 | -3.2759E-01 | 4.1964E-01 | -4.0259E-01 | 3.0643E-01 | -1.6442E-01 | 5.7553E-02 | -1.2361E-02 | 1.475E-03 | -7.4923E-05 |
| 14 | 99 | -3.1596E-01 | 3.4075E-01 | -2.9579E-01 | 1.9824E-01 | -9.3792E-02 | 2.9284E-02 | -5.7032E-03 | 6.2633E-04 | -2.9524E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.117 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.8 deg | 2.75 | mm | 0.055 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 6.243 mm and the rays meet; with
  the printed ones it is 6.133 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
