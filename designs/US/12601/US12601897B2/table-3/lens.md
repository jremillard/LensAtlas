# Miniature camera lens, 5 elements, 3.85 mm, f/1.79

- lens: US12601897B2/table-3
- source: US12601897B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 1.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.85 mm at f/1.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4176 behind surface 1, as printed in the patent.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5351 | 0.7029 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.7962 | 0.0586 | air | asphere |
| 3 | 3.9312 | 0.2646 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.3310 | 0.3713 | air | asphere |
| 5 | 7.6054 | 0.3868 | 1.55 / 56.1 | element 3, asphere |
| 6 | 19.8240 | 0.37 | air | asphere |
| 7 | -32.2782 | 0.5694 | 1.67 / 20.4 | element 4, asphere |
| 8 | -7.1095 | 0.485 | air | asphere |
| 9 | 2.4773 | 0.5798 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.1857 | 0.3153 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.2365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2603 | 1.243E-02 | -2.8152E-04 | -6.6131E-04 | -2.5249E-04 | -9.1243E-05 | -2.1999E-05 | -9.572E-06 | -1.6729E-06 | -2.5344E-06 |
| 2 | 39.2373 | -7.7377E-02 | 4.8917E-03 | -4.4153E-03 | 2.3163E-04 | -2.6043E-04 | -1.9245E-05 | -2.2082E-05 | -1.1063E-05 | -3.6232E-06 |
| 3 | -18.5651 | -3.4191E-02 | 1.4536E-02 | -3.2798E-03 | 6.7902E-04 | -1.3829E-04 | -3.9528E-06 | -7.8283E-06 | -5.5518E-06 | 1.3059E-07 |
| 4 | 2.0986 | -2.0354E-02 | 1.0794E-02 | 1.6618E-04 | 5.0235E-04 | 5.6546E-05 | -3.5131E-06 | -3.8416E-06 | -8.8233E-06 | -8.2152E-08 |
| 5 | 49.5583 | -1.152E-01 | 5.0547E-03 | 3.9277E-03 | 1.6421E-03 | 1.4013E-04 | -1.2574E-04 | -1.4277E-04 | -4.3896E-05 | -2.0329E-05 |
| 6 | -43.3688 | -1.4404E-01 | 1.6624E-03 | 6.7356E-03 | 3.6824E-03 | 1.2742E-03 | 5.2323E-04 | 1.367E-04 | 4.3309E-05 | 5.7417E-06 |
| 7 | 99 | -2.279E-01 | -5.1047E-02 | -8.0689E-03 | 2.1049E-03 | 1.5759E-03 | 9.7538E-04 | 3.8689E-04 | 1.2597E-04 | 2.9108E-05 |
| 8 | 11.2196 | -2.5074E-01 | -7.8997E-03 | 3.2674E-03 | 1.0388E-02 | -2.7305E-03 | -2.2189E-04 | -5.3993E-04 | -1.0674E-04 | -7.7688E-05 |
| 9 | -19.2122 | -1.15E+00 | 4.0009E-01 | -8.767E-02 | 3.3195E-02 | -1.7341E-02 | 4.8039E-03 | -3.938E-04 | 1.8994E-04 | -1.4143E-04 |
| 10 | -5.8342 | -1.4476E+00 | 9.2182E-02 | -4.7937E-02 | 4.8132E-02 | 7.0324E-04 | 7.5132E-03 | 5.0404E-04 | 6.5697E-04 | -4.4028E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0586 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.85 mm and the rays meet; with
  the printed ones it is 3.799 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
