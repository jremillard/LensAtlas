# Telephoto lens, 5 elements, 2.06 mm, f/1.28

- lens: US11525980B2/table-25
- source: US11525980B2
- example: Table 25, TABLE-US-00025 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.06
- f_number: 1.28
- half_field_deg: 89.0
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens group". It has 5
elements and 6 aspheric surfaces. The focal length is 2.06 mm at f/1.28, with a half field of 89.0
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2500 from surface 1.
- Stop: surface 5.
- F-number 1.28 (focal length divided by entrance pupil diameter).
- Half field: 89.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.8501 | 1.9815 | 1.73 / 54.7 | element 1 |
| 2 | 6.3856 | 3.8026 | air |  |
| 3 | -6.4011 | 3.1189 | 1.53 / 55.8 | element 2, asphere |
| 4 | 21.0271 | 2.8231 | air | asphere |
| 5 | infinity | 0.3002 | air | stop |
| 6 | -20.3505 | 2.1005 | 1.62 / 23.5 | element 3, asphere |
| 7 | -4.0615 | 0.9393 | air | asphere |
| 8 | 8.1494 | 3.8629 | 1.64 / 55.4 | element 4 |
| 9 | -6.3360 | 0.4847 | air |  |
| 10 | 53.5389 | 2.6433 | 1.62 / 23.5 | element 5, asphere |
| 11 | 9.8754 | 0.3109 | air | asphere |
| 12 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.0807 | air |  |
| 14 | infinity | 0.5 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -5.2898 | 4.8019E-03 | -2.8948E-04 | 1.422E-05 | -4.5175E-07 | 8.2506E-09 | -6.4665E-11 | -1.3144E-33 |
| 4 | 64.1935 | 9.4138E-03 | 1.5144E-03 | -8.3688E-04 | 2.9209E-04 | -5.8674E-05 | 6.6169E-06 | -3.1001E-07 |
| 6 | 51.9463 | -3.3958E-03 | -9.0888E-04 | 5.0408E-04 | -2.8887E-04 | 8.3335E-05 | -1.3157E-05 | 8.0987E-07 |
| 7 | 0.6513 | -2.2888E-04 | 2.9539E-05 | -3.5361E-05 | 7.216E-06 | -8.4803E-07 | 2.3037E-08 | 9.5226E-10 |
| 10 | -93.0351 | -7.495E-03 | 5.2031E-04 | -2.6987E-04 | 6.2959E-05 | -9.2725E-06 | 7.5441E-07 | -2.6198E-08 |
| 11 | -1.8607 | -8.3022E-03 | -3.0456E-04 | 9.2044E-05 | -1.4029E-05 | 1.3096E-06 | -6.4807E-08 | 1.273E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.52 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.53 / 55.8
  the focal length is 2.017 mm and the rays meet; with the printed ones it is 2.019 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
