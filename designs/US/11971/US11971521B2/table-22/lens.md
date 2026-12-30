# Miniature camera lens, 4 elements, 1.79 mm, f/1.13

- lens: US11971521B2/table-22
- source: US11971521B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.79
- f_number: 1.13
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It has
4 elements and 8 aspheric surfaces. The focal length is 1.79 mm at f/1.13, with a half field of 8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: 0.0787 behind surface 1, as printed in the patent.
- F-number 1.13 (focal length divided by entrance pupil diameter).
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4100 | 0.2145 | 1.53 / 56.2 | element 1, asphere |
| 2 | 1.1463 | 0.1109 | air | asphere |
| 3 | 1.0508 | 0.3919 | 1.63 / 20.4 | element 2, asphere |
| 4 | 1.8263 | 0.2402 | air | asphere |
| 5 | -4.6309 | 0.5564 | 1.53 / 56.2 | element 3, asphere |
| 6 | 10.0000 | 0.0808 | air | asphere |
| 7 | 0.5221 | 0.2902 | 1.63 / 20.4 | element 4, asphere |
| 8 | 0.8362 | 0.3671 | air | asphere |
| 9 | infinity | 0.22 | 1.51 / 64.2 | filter or cover glass |
| 10 | infinity | 0.4706 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.5245 | 1.8836E-01 | -1.4805E+00 | 1.3164E+01 | -7.3771E+01 | 2.5541E+02 | -5.5555E+02 | 7.3568E+02 | -5.4216E+02 | 1.6933E+02 |
| 2 | -23.462 | 6.9891E-01 | -8.3021E+00 | 4.4206E+01 | -1.5515E+02 | 3.5131E+02 | -4.9527E+02 | 4.0205E+02 | -1.5714E+02 | 1.5554E+01 |
| 3 | -13.7705 | 8.5071E-01 | -7.093E+00 | 3.7997E+01 | -1.7583E+02 | 5.8199E+02 | -1.2839E+03 | 1.7808E+03 | -1.3977E+03 | 4.703E+02 |
| 4 | -13.0487 | 3.188E-01 | -7.0883E-01 | -1.4903E+00 | 3.3567E+00 | 6.1753E+00 | -2.9725E+01 | 4.0641E+01 | -2.4386E+01 | 5.5314E+00 |
| 5 | -99 | 3.0128E-01 | -3.1529E+00 | 2.0213E+01 | -8.502E+01 | 2.2306E+02 | -3.6438E+02 | 3.5696E+02 | -1.9021E+02 | 4.2193E+01 |
| 6 | -99 | -3.2469E+00 | 1.4948E+01 | -5.0691E+01 | 1.1851E+02 | -1.8291E+02 | 1.7694E+02 | -9.7756E+01 | 2.4924E+01 | -1.0824E+00 |
| 7 | -4.7484 | 6.8918E-01 | -3.3884E+00 | 7.9096E+00 | -1.4613E+01 | 2.2858E+01 | -2.7353E+01 | 2.1565E+01 | -9.6126E+00 | 1.8105E+00 |
| 8 | -0.9976 | 6.9917E-01 | -5.4904E+00 | 1.4463E+01 | -2.3281E+01 | 2.4479E+01 | -1.6904E+01 | 7.4058E+00 | -1.8708E+00 | 2.0779E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.79 | mm | 0.0275 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.811 mm) can differ a little from the printed one.
- Field: the patent also prints the image height 1.6 mm.
