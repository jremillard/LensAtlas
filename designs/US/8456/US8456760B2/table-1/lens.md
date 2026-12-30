# Miniature camera lens, 3 elements, 2.38 mm, f/2.46

- lens: US8456760B2/table-1
- source: US8456760B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.38
- f_number: 2.46
- half_field_deg: 30.845
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Wcube Co., Ltd. from the patent "Lens system with high resolution, low
chromatic aberration, and long flange back". It has 3 elements and 6 aspheric surfaces. The focal
length is 2.38 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.04 behind surface 1, as printed in the patent.
- F-number 2.46 (focal length divided by entrance pupil diameter).
- Half field: 30.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.59 | 0.44 | 1.53 / 56.0 | element 1, asphere |
| 2 | 59.65 | 0.47 | air | asphere |
| 3 | -1.13 | 0.72 | 1.53 / 56.0 | element 2, asphere |
| 4 | -0.62 | 0.06 | air | asphere |
| 5 | 3.25 | 0.52 | 1.63 / 23.4 | element 3, asphere |
| 6 | 0.86 | 0.85 | air | asphere |
| 7 | infinity | 0.3 | 1.52 / 58.6 | filter or cover glass |
| 8 | infinity | 0.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.348 | -1.404E-01 | -3.103E-01 | 7.103E-01 | -2.1641E+00 |
| 2 | 0 | 2.59E-02 | -2.896E-01 | 1.8355E+00 | -1.6354E+00 |
| 3 | -0.515 | 5.28E-02 | -1.4223E+00 | 3.9463E+00 | -2.405E+00 |
| 4 | -2.6641 | -4.343E-01 | 1.695E-01 | -7.1E-03 | 1.008E-01 |
| 5 | 0 | -3.171E-01 | 1.164E-01 | 1.188E-01 | -1.543E-01 |
| 6 | -6.7585 | -2.152E-01 | 1.657E-01 | -8.5E-02 | 1.46E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.38 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.534 for 1.53 / 56.0 the focal length is
  2.383 mm and the rays meet; with the printed ones it is 2.416 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
