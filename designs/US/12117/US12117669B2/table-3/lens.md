# Wide-angle lens, 4 elements, 2.28 mm, f/2.06

- lens: US12117669B2/table-3
- source: US12117669B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.28
- f_number: 2.06
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.28 mm at f/2.06, with a
half field of 54.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: 0.0261 behind surface 1, as printed in the patent.
- F-number 2.06 (focal length divided by entrance pupil diameter).
- Half field: 54.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5653 | 0.45 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.7388 | 0.1291 | air | asphere |
| 3 | 4.8882 | 0.3375 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.2449 | 0.1147 | air | asphere |
| 5 | -10.8506 | 1.1273 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.8114 | 0.045 | air | asphere |
| 7 | 1.6049 | 0.5022 | 1.64 / 23.5 | element 4, asphere |
| 8 | 0.6633 | 0.6252 | air | asphere |
| 9 | infinity | 0.315 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.3873 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.03 | -5.7949E-03 | -4.5478E-04 | -9.567E-05 | -1.1034E-05 | -2.3345E-05 | -1.0391E-05 | -1.3581E-05 | -6.0319E-06 | -6.7475E-06 |
| 2 | -90 | -1.0071E-01 | -8.5803E-03 | -1.4588E-03 | -1.5949E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -42.1109 | -1.7864E-01 | -2.3457E-02 | -5.2909E-03 | -1.2367E-03 | -3.777E-04 | -3.2674E-05 | -3.8582E-05 | -1.5095E-05 | -2.0879E-05 |
| 4 | -8.5094 | -2.1579E-01 | -2.5567E-02 | -3.1524E-03 | -1.4397E-03 | 1.7488E-04 | 6.0286E-05 | -3.5694E-05 | -2.4856E-05 | 6.9215E-06 |
| 5 | 37.1699 | 1.0737E-01 | -9.6431E-03 | 4.8342E-03 | -4.122E-04 | 5.215E-04 | -1.0825E-04 | -4.3736E-05 | -1.6229E-05 | 2.873E-05 |
| 6 | -0.934 | 1.9767E-01 | 2.3617E-02 | 2.0647E-02 | 1.638E-03 | -5.6655E-04 | -1.3527E-04 | 8.004E-05 | 1.2381E-04 | 1.0149E-06 |
| 7 | -1.1984 | -9.206E-01 | 8.4795E-02 | -1.7837E-02 | 6.0006E-03 | -1.1983E-03 | 5.0846E-04 | -6.5964E-04 | -2.4615E-04 | -2.699E-04 |
| 8 | -3.3793 | -9.4178E-01 | 9.9016E-02 | -3.798E-02 | 1.2231E-02 | -3.3746E-03 | 2.5186E-04 | -1.3762E-03 | -5.1242E-04 | -1.5913E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.28 | mm | 0.0476 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.275 mm and the rays meet; with
  the printed ones it is 2.239 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
