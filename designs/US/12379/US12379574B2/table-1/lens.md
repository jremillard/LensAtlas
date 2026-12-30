# Miniature camera lens, 6 elements, 3.35 mm, f/1.91

- lens: US12379574B2/table-1
- source: US12379574B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.35
- f_number: 1.91
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.35 mm at f/1.91, with a
half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: 0.2893 behind surface 1, as printed in the patent.
- F-number 1.91 (focal length divided by entrance pupil diameter).
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1751 | 0.5651 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.2391 | 0.0985 | air | asphere |
| 3 | -23.1258 | 0.2 | 1.68 / 19.2 | element 2, asphere |
| 4 | 7.1999 | 0.2217 | air | asphere |
| 5 | 34.6820 | 0.2726 | 1.62 / 25.8 | element 3, asphere |
| 6 | -57.4362 | 0.1818 | air | asphere |
| 7 | 20.9064 | 0.2033 | 1.68 / 19.2 | element 4, asphere |
| 8 | 6.7939 | 0.3157 | air | asphere |
| 9 | 2.8560 | 0.4225 | 1.54 / 55.7 | element 5, asphere |
| 10 | -4.4039 | 0.3462 | air | asphere |
| 11 | -4.6102 | 0.33 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.7193 | 0.1071 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.479 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2109 | -3.1379E-02 | -1.1185E-02 | -4.8276E-03 | -1.666E-03 | -5.6023E-04 | -1.1319E-04 | -3.0118E-05 | 9.3646E-06 | -8.385E-06 |
| 2 | -29.8828 | -3.2082E-02 | -4.947E-03 | -8.1782E-04 | -1.1209E-04 | -7.419E-06 | -1.3854E-05 | -1.6076E-05 | -1.3315E-05 | -4.0271E-06 |
| 3 | 99 | 2.2595E-02 | 1.1642E-02 | 1.0023E-03 | 5.9898E-04 | 7.1322E-05 | 8.9613E-06 | -2.4088E-05 | -1.1215E-05 | -1.1297E-05 |
| 4 | 21.8611 | 3.7134E-02 | 8.8056E-03 | 1.192E-03 | 4.9617E-04 | 1.4464E-04 | 4.2123E-05 | 1.5087E-05 | 2.3047E-06 | 9.0872E-07 |
| 5 | 99 | -8.8107E-02 | -4.5229E-03 | 4.9587E-04 | 5.7372E-04 | 1.2047E-04 | 3.5772E-05 | -1.3459E-05 | 5.4234E-07 | -3.9992E-08 |
| 6 | 99 | -1.3285E-01 | 4.4453E-03 | 4.6432E-03 | 1.8441E-03 | 9.7504E-05 | -1.4702E-05 | -3.4414E-05 | -1.4605E-05 | 3.0657E-07 |
| 7 | 99 | -2.6456E-01 | 6.4022E-02 | -1.0803E-02 | -2.6113E-03 | -1.2661E-03 | 8.4093E-04 | -2.3775E-04 | -3.009E-04 | -6.6381E-05 |
| 8 | 5.073 | -3.5876E-01 | 1.0671E-01 | -3.74E-02 | 4.5479E-04 | 2.4858E-04 | 5.9527E-04 | -8.7208E-04 | -1.0281E-04 | 6.2694E-05 |
| 9 | -11.8006 | -7.0037E-01 | 4.8421E-02 | 4.9749E-02 | -2.7996E-03 | -1.1076E-02 | -3.6271E-03 | -1.0799E-03 | -3.0966E-04 | 1.4857E-04 |
| 10 | 0 | -7.0402E-02 | -8.4221E-02 | 2.5029E-02 | 4.8929E-03 | 4.5097E-03 | 4.7099E-03 | 3.2015E-04 | -8.6271E-04 | -1.9294E-04 |
| 11 | -1.9952 | -2.5367E-01 | 3.3379E-01 | -1.6711E-01 | 8.5304E-02 | -3.7072E-02 | 1.2437E-02 | -3.8405E-03 | 1.2646E-03 | -2.8141E-04 |
| 12 | -15.8462 | -1.2389E+00 | 2.5206E-01 | -4.4859E-02 | 4.8749E-02 | -1.8295E-02 | 5.0633E-03 | -2.7968E-03 | 1.1763E-03 | -4.5656E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0445 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2 the focal length is 3.347 mm and the rays meet; with
  the printed ones it is 3.312 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
