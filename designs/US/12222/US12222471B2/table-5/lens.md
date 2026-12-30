# Miniature camera lens, 5 elements, 8.5 mm, f/2.8

- lens: US12222471B2/table-5
- source: US12222471B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.5
- f_number: 2.8
- half_field_deg: 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 8.5 mm at f/2.8, with a half field of
13.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.501 behind surface 1, as printed in the patent.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 13.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.103 | 1.134 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -13.550 | 0.5 | air | asphere |
| 3 | 5.108 | 0.099 | 1.6700 / 19.39 | element 2, asphere |
| 4 | 2.048 | 0.252 | air | asphere |
| 5 | -8.923 | 0.367 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -242.748 | 2.112 | air | asphere |
| 7 | -4.183 | 0.799 | 1.6700 / 19.39 | element 4, asphere |
| 8 | -3.930 | 0.121 | air | asphere |
| 9 | -7.912 | 0.834 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -20.940 | 0.295 | air | asphere |
| 11 | infinity | 0.248 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.966 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0054192 | -9.6598E-04 | 7.6006E-04 | -1.4451E-03 | 2.4674E-03 | -1.9225E-03 | 8.1683E-04 | -1.4273E-04 | -2.1759E-06 | 3.8162E-06 |
| 2 | -151.76 | 1.1006E-02 | 5.1018E-02 | -1.5071E-01 | 2.4837E-01 | -2.5302E-01 | 1.6204E-01 | -6.3077E-02 | 1.3624E-02 | -1.2503E-03 |
| 3 | -53.669 | -9.5593E-03 | 6.915E-02 | -1.6602E-01 | 3.0215E-01 | -3.8177E-01 | 3.0662E-01 | -1.4967E-01 | 4.0753E-02 | -4.8988E-03 |
| 4 | 1.7309 | -1.3908E-01 | 2.163E-01 | -7.1461E-01 | 1.9982E+00 | -3.6231E+00 | 4.1546E+00 | -2.9125E+00 | 1.1383E+00 | -1.915E-01 |
| 5 | 1.1663 | 4.6232E-02 | 5.4561E-02 | -1.3466E-03 | -4.3671E-02 | 1.1415E-01 | -1.3565E-01 | 8.886E-02 | -3.036E-02 | 3.7527E-03 |
| 6 | -9.3254E+06 | 8.7718E-02 | 4.246E-02 | 3.4104E-02 | -1.7927E-01 | 3.311E-01 | -3.6459E-01 | 2.3232E-01 | -7.7398E-02 | 1.0377E-02 |
| 7 | -26.924 | -3.7424E-02 | 5.3063E-02 | -7.5832E-02 | 5.8206E-02 | -2.6297E-02 | 7.2422E-03 | -1.2011E-03 | 1.1099E-04 | -4.4951E-06 |
| 8 | 1.5303 | -9.2496E-02 | 1.2981E-01 | -1.0324E-01 | 4.9422E-02 | -1.4892E-02 | 2.8343E-03 | -3.2613E-04 | 2.0318E-05 | -5.1266E-07 |
| 9 | 4.1896 | -2.0186E-01 | 1.6656E-01 | -7.7202E-02 | 1.912E-02 | -2.0839E-03 | -6.9505E-05 | 4.3421E-05 | -4.2601E-06 | 1.4162E-07 |
| 10 | -4385.3 | -1.0372E-01 | 4.2947E-02 | -2.2939E-03 | -6.0352E-03 | 2.8412E-03 | -6.3801E-04 | 8.061E-05 | -5.5187E-06 | 1.5978E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.5 | mm | 0.034 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 13, 14.
- The printed angle is the full field; half of it is given here.
- A12 of surface 6 is "3.311OE-O1" in the patent text, with letters for the zeros: 3.3110E-01. With
  it the rays of the whole field meet.
