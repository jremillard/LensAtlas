# Wide-angle lens, 4 elements, 2.06 mm, f/2.15

- lens: US12117669B2/table-5
- source: US12117669B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.06
- f_number: 2.15
- half_field_deg: 53.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.06 mm at f/2.15, with a
half field of 53.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: 0.0216 behind surface 1, as printed in the patent.
- F-number 2.15 (focal length divided by entrance pupil diameter).
- Half field: 53.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1191 | 0.4147 | 1.55 / 56.1 | element 1, asphere |
| 2 | 207.2000 | 0.1967 | air | asphere |
| 3 | 3.1920 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.3180 | 0.1388 | air | asphere |
| 5 | -4.1071 | 0.9834 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.7378 | 0.042 | air | asphere |
| 7 | 1.2756 | 0.42 | 1.64 / 23.5 | element 4, asphere |
| 8 | 0.5664 | 0.5282 | air | asphere |
| 9 | infinity | 0.294 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.2943 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11.3704 | -1.0832E-02 | -4.5643E-04 | -4.2432E-05 | 7.0834E-06 | -1.2673E-05 | -2.7764E-06 | -7.4491E-06 | -1.4842E-06 | -4.0384E-06 |
| 2 | -90 | -6.1937E-02 | -1.3411E-03 | 1.5837E-04 | 9.8083E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | -43.0159 | -1.3595E-01 | -1.0762E-02 | 1.5877E-03 | 6.3451E-04 | 1.9148E-05 | -2.7342E-05 | -1.1491E-05 | 7.4352E-06 | -8.3276E-07 |
| 4 | -2.0933 | -1.5241E-01 | -1.0642E-02 | 1.925E-03 | -5.569E-04 | -1.1988E-04 | -2.5422E-05 | 3.799E-05 | -1.1296E-06 | 4.8428E-06 |
| 5 | 6.7198 | 1.4169E-01 | -8.0331E-03 | 1.7996E-03 | 3.1029E-04 | 3.8363E-05 | -1.8697E-04 | 1.3603E-04 | -4.2682E-05 | 6.3823E-06 |
| 6 | -0.9489 | 1.8042E-01 | 1.4028E-02 | 1.7877E-02 | 8.0918E-04 | 2.1263E-04 | -6.5535E-05 | 3.0236E-05 | 4.0484E-05 | -8.0132E-06 |
| 7 | -1.334 | -1.087E+00 | 1.1244E-01 | -1.9674E-02 | 1.0338E-02 | -2.3093E-03 | -1.6597E-03 | -1.8806E-03 | -8.7049E-04 | -3.7892E-04 |
| 8 | -3.0175 | -1.0778E+00 | 1.1696E-01 | -4.8774E-02 | 1.8131E-02 | -7.9999E-03 | -4.9231E-04 | -2.8944E-03 | -8.6913E-04 | -4.296E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.0323 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.057 mm and the rays meet; with
  the printed ones it is 2.034 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
