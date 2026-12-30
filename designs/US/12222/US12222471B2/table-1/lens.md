# Miniature camera lens, 5 elements, 8.07 mm, f/2.8

- lens: US12222471B2/table-1
- source: US12222471B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.07
- f_number: 2.8
- half_field_deg: 13.78
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 8.07 mm at f/2.8, with a half field of
13.78 degrees.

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
- Half field: 13.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.992 | 1.191 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -25.974 | 0.166 | air | asphere |
| 3 | 4.516 | 0.261 | 1.6700 / 19.39 | element 2, asphere |
| 4 | 1.981 | 0.546 | air | asphere |
| 5 | -11.054 | 0.314 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -109.262 | 2.112 | air | asphere |
| 7 | -4.536 | 0.742 | 1.6700 / 19.39 | element 4, asphere |
| 8 | -3.643 | 0.07 | air | asphere |
| 9 | -5.007 | 0.416 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -124.156 | 0.295 | air | asphere |
| 11 | infinity | 0.248 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0030991 | -2.2669E-04 | 4.5942E-04 | -1.5944E-03 | 2.4418E-03 | -1.9329E-03 | 8.1296E-04 | -1.4332E-04 | -2.5829E-06 | 3.3488E-06 |
| 2 | -116.67 | 1.1772E-02 | 5.2252E-02 | -1.5099E-01 | 2.4818E-01 | -2.5312E-01 | 1.6202E-01 | -6.307E-02 | 1.3629E-02 | -1.2553E-03 |
| 3 | -42.159 | -4.3967E-03 | 7.4606E-02 | -1.6234E-01 | 3.0346E-01 | -3.8186E-01 | 3.0607E-01 | -1.5006E-01 | 4.0653E-02 | -4.6482E-03 |
| 4 | 1.6852 | -1.182E-01 | 2.2399E-01 | -7.1579E-01 | 1.9974E+00 | -3.6233E+00 | 4.1546E+00 | -2.9126E+00 | 1.1384E+00 | -1.9184E-01 |
| 5 | 11.184 | 4.0867E-02 | 5.138E-02 | -3.2294E-03 | -4.5168E-02 | 1.1298E-01 | -1.3625E-01 | 8.9226E-02 | -3.059E-02 | 4.2323E-03 |
| 6 | 5552.7 | 6.6187E-02 | 3.5003E-02 | 3.5623E-02 | -1.7131E-01 | 3.3306E-01 | -3.6726E-01 | 2.3206E-01 | -7.7537E-02 | 1.0456E-02 |
| 7 | -3.1873 | -2.8347E-02 | 5.1045E-02 | -7.6882E-02 | 5.8419E-02 | -2.6289E-02 | 7.2359E-03 | -1.201E-03 | 1.1147E-04 | -4.4846E-06 |
| 8 | 1.2469 | -9.5037E-02 | 1.286E-01 | -1.0326E-01 | 4.9422E-02 | -1.4892E-02 | 2.8347E-03 | -3.2607E-04 | 2.0323E-05 | -5.0662E-07 |
| 9 | 1.7379 | -1.9694E-01 | 1.6766E-01 | -7.7141E-02 | 1.9118E-02 | -2.0846E-03 | -6.957E-05 | 4.3418E-05 | -4.259E-06 | 1.4152E-07 |
| 10 | -2.3004E+06 | -1.021E-01 | 4.3814E-02 | -2.3342E-03 | -6.0401E-03 | 2.8405E-03 | -6.3803E-04 | 8.0621E-05 | -5.5168E-06 | 1.5992E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.07 | mm | 0.0323 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.78 deg | 2 | mm | 0.04 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 13, 14.
