# Camera lens, 7 elements, 8.469 mm, f/1.43

- lens: US12449640B2/table-7
- source: US12449640B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.469
- f_number: 1.43
- half_field_deg: 30.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 8.469 mm at f/1.43, with a half field of 30.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.43 (focal length divided by entrance pupil diameter).
- Half field: 30.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.41000 | 0.85 | 1.5710 / 50.80 | element 1 |
| 2 | 6.55795 | 5.638 | air |  |
| 3 | 22.51701 | 2.402 | 1.8062 / 40.91 | element 2, asphere |
| 4 | -16.28053 | 0.79 | air | asphere |
| 5 | infinity | 3.41 | air | stop |
| 6 | 18.67790 | 3.258 | 1.4970 / 81.55 | element 3 |
| 7 | -8.16992 | 0.75 | 1.7888 / 28.43 | element 4 |
| 8 | -9.48060 | 0.29 | air |  |
| 9 | -9.61268 | 0.75 | 1.7888 / 28.43 | element 5 |
| 10 | 10.02255 | 4.005 | 1.8160 / 46.62 | element 6 |
| 11 | -12.44593 | 0.1 | air |  |
| 12 | 9.32415 | 2.652 | 1.6930 / 52.93 | element 7, asphere |
| 13 | 7.18184 | 2.707 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.20 | filter or cover glass |
| 15 | infinity | 3.225 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.20 | filter or cover glass |
| 17 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.5214326E-04 | -4.5973696E-07 | -4.0995636E-07 | 1.5382467E-08 | -3.6913561E-10 | 0 | 0 |
| 4 | 0 | -2.2037489E-04 | -3.3178477E-06 | -3.6883093E-08 | -2.7560032E-09 | -2.5144417E-11 | 3.1084308E-12 | -1.1517492E-13 |
| 12 | 0 | -1.7434616E-04 | -3.4264171E-05 | 1.1123196E-05 | -2.3077836E-06 | 2.375123E-07 | -1.2310838E-08 | 2.5431801E-10 |
| 13 | 0 | 2.501701E-04 | 6.8482079E-05 | -3.0647236E-05 | 5.7059095E-06 | -6.0091107E-07 | 3.2022198E-08 | -6.6527674E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.469 | mm | 0.0339 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.05 deg | 4.626 | mm | 0.0925 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
