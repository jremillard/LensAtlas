# Miniature camera lens, 5 elements, 2.5 mm, f/1.77

- lens: US10451843B2/table-3
- source: US10451843B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 1.77
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device including the same". It has 5 elements and 9 aspheric surfaces. The focal length
is 2.5 mm at f/1.77, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.77 (focal length divided by entrance pupil diameter).
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.475 | 1.5448 / 56.05 | element 1, asphere |
| 2 | 4.998 | 0.308 | air | asphere |
| 3 | infinity | -0.13 | air | stop |
| 4 | 1.139 | 0.562 | 1.5448 / 56.05 | element 2, asphere |
| 5 | -3.268 | 0.025 | air | asphere |
| 6 | 4.342 | 0.2 | 1.63972 / 23.52 | element 3, asphere |
| 7 | 1.462 | 0.54 | air |  |
| 8 | -2.019 | 0.558 | 1.5448 / 56.05 | element 4, asphere |
| 9 | -0.571 | 0.025 | air | asphere |
| 10 | 3.976 | 0.341 | 1.5448 / 56.05 | element 5, asphere |
| 11 | 0.58 | 0.257 | air | asphere |
| 12 | infinity | 0.33 | 1.5168 / 64.2 | filter or cover glass |
| 13 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.0164107E-02 | 1.3605078E-02 | 3.78689763E-01 | -1.012204898E+00 | 1.415387113E+00 | -1.094807662E+00 | 4.05256515E-01 | -2.4110342E-02 | -1.7089044E-02 |
| 2 | 0 | -3.90753084E-01 | 2.10490962E-01 | 6.503072125E+00 | -4.315082046E+01 | 1.488035799E+02 | -3.055670979E+02 | 3.738740318E+02 | -2.515163493E+02 | 7.169692671E+01 |
| 4 | -0.885643473 | -3.6364479E-01 | 1.279135352E+00 | -7.831679985E+00 | 4.143851016E+01 | -1.45652801E+02 | 3.217372032E+02 | -4.308108498E+02 | 3.196009991E+02 | -1.011274401E+02 |
| 5 | -3.204409128 | -2.5654748E-02 | -1.419730925E+00 | 1.035840038E+01 | -4.56136814E+01 | 1.282737197E+02 | -2.307770068E+02 | 2.554477096E+02 | -1.574967178E+02 | 4.082407651E+01 |
| 6 | 0 | -4.6075572E-02 | 5.6085558E-02 | -4.586040109E+00 | 4.091596869E+01 | -1.776437825E+02 | 4.404871781E+02 | -6.367399937E+02 | 5.007978193E+02 | -1.659719091E+02 |
| 8 | 0 | -4.3221787E-02 | -4.65350436E-01 | 1.734367196E+00 | -4.97992594E+00 | 1.308410323E+01 | -1.836279043E+01 | 1.223441959E+01 | -3.196718867E+00 | 0 |
| 9 | -6.18082836 | -1.515481844E+00 | 7.667730336E+00 | -3.068849364E+01 | 8.463073419E+01 | -1.563603438E+02 | 1.89889622E+02 | -1.433290289E+02 | 6.034770407E+01 | -1.078021256E+01 |
| 10 | 3.316851548 | -5.1536832E-01 | 8.92980365E-01 | -1.216638787E+00 | 1.335038884E+00 | -1.080279942E+00 | 6.01057367E-01 | -2.14757048E-01 | 4.4028423E-02 | -3.919356E-03 |
| 11 | -5.827272075 | -2.99415707E-01 | 4.71822376E-01 | -5.84513552E-01 | 5.14552915E-01 | -3.12248805E-01 | 1.26326232E-01 | -3.2314339E-02 | 4.711768E-03 | -2.98245E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
