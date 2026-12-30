# Wide-angle lens, 5 elements, 2.99 mm

- lens: US10921560B2/table-16
- source: US10921560B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.99 mm, with a half
field of 45.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1816 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3944 | 0.4238 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.4578 | 0.3731 | air | asphere |
| 3 | -4.5919 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | infinity | 0.0578 | air | asphere |
| 5 | 23.8057 | 0.7091 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.5574 | 0.1831 | air | asphere |
| 7 | -4.5184 | 0.4658 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9562 | 0.387 | air | asphere |
| 9 | -1.8128 | 0.3008 | 1.55 / 56.1 | element 5, asphere |
| 10 | 1.3703 | 0.399 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5068 | -2.8577E-02 | 5.5611E-01 | -5.2625E+00 | 3.0213E+01 | -1.0811E+02 | 2.4208E+02 | -3.2948E+02 | 2.4876E+02 | -8.0307E+01 |
| 2 | -67.0297 | 2.1131E-01 | -5.2761E-01 | 3.6905E-01 | 9.0052E+00 | -7.1873E+01 | 2.6662E+02 | -5.4991E+02 | 5.9959E+02 | -2.7139E+02 |
| 3 | 34.247 | -1.9985E-01 | -4.2155E-02 | -1.0958E+00 | 9.9352E+00 | -4.3212E+01 | 8.7781E+01 | -6.0371E+01 | -5.3316E+01 | 7.249E+01 |
| 4 | -50.5 | 8.6491E-03 | -1.8027E+00 | 9.4105E+00 | -2.9826E+01 | 6.1307E+01 | -7.9695E+01 | 6.3056E+01 | -2.7908E+01 | 5.4045E+00 |
| 5 | 48.1764 | 1.4731E-01 | -1.9525E+00 | 8.2934E+00 | -2.2293E+01 | 3.9263E+01 | -4.3932E+01 | 2.998E+01 | -1.1389E+01 | 1.8493E+00 |
| 6 | 0.7139 | 6.9896E-02 | -6.2367E-01 | 4.8006E-01 | 4.412E-01 | -1.0821E+00 | 7.479E-01 | -1.7421E-01 | 0 | 0 |
| 7 | 9.4036 | 1.7268E-01 | -3.4982E-01 | -6.5699E-01 | 2.1349E+00 | -2.0979E+00 | 9.0844E-01 | -9.8361E-02 | -5.0848E-02 | 1.3304E-02 |
| 8 | -3.9188 | -5.2021E-03 | 1.8134E-01 | -8.9732E-01 | 1.5275E+00 | -1.2409E+00 | 5.5917E-01 | -1.4507E-01 | 2.0515E-02 | -1.2395E-03 |
| 9 | -0.0707 | 2.3782E-01 | -9.1092E-01 | 1.6269E+00 | -1.6855E+00 | 1.0765E+00 | -4.2363E-01 | 1.0009E-01 | -1.3058E-02 | 7.2616E-04 |
| 10 | -2.499 | -3.128E-01 | 2.9106E-01 | -1.8857E-01 | 8.4367E-02 | -2.6291E-02 | 5.629E-03 | -7.8905E-04 | 6.4922E-05 | -2.3622E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.0411 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.992 mm and the rays meet; with the printed ones it is
  2.956 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
