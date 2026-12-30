# Wide-angle lens, 5 elements, 2 mm, f/1.26

- lens: US11525980B2/table-16
- source: US11525980B2
- example: Table 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2
- f_number: 1.26
- half_field_deg: 86.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens group". It has 5
elements and 8 aspheric surfaces. The focal length is 2 mm at f/1.26, with a half field of 86.4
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
- F-number 1.26 (focal length divided by entrance pupil diameter).
- Half field: 86.4 degrees.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.0000 | 1.5 | 1.53 / 55.9 | element 1, asphere |
| 2 | 3.0890 | 2.1977 | air | asphere |
| 3 | -89.9576 | 0.7 | 1.53 / 55.8 | element 2, asphere |
| 4 | 7.9710 | 1.7033 | air | asphere |
| 5 | infinity | 0.5402 | air | stop |
| 6 | -9.0533 | 1.7049 | 1.62 / 23.5 | element 3, asphere |
| 7 | -4.0174 | 0.1801 | air | asphere |
| 8 | 8.4206 | 2.6939 | 1.64 / 55.4 | element 4 |
| 9 | -7.8990 | 2.0205 | air |  |
| 10 | 12.1728 | 3.5941 | 1.62 / 23.5 | element 5, asphere |
| 11 | -10.0585 | 0.2686 | air | asphere |
| 12 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 0.5 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.451916 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 5.9912E-04 | -6.0334E-06 | 2.7935E-08 | 3.3796E-11 | 0 | 0 | 0 |
| 2 | -0.6169 | -1.5323E-03 | 3.7943E-06 | 7.5651E-06 | 1.249E-06 | 0 | 0 | 0 |
| 3 | 6.7597 | 4.6269E-03 | -2.3413E-04 | -7.7858E-06 | -1.8065E-07 | 8.2506E-09 | -6.4665E-11 | 0 |
| 4 | 1.3878 | 1.6592E-02 | 1.6839E-03 | -8.0636E-04 | 3.2694E-04 | -5.8674E-05 | 6.6169E-06 | -3.1001E-07 |
| 6 | 4.4684 | -2.1859E-03 | -7.9392E-04 | 4.6212E-04 | -2.7036E-04 | 8.3335E-05 | -1.3157E-05 | 8.0987E-07 |
| 7 | 0.7073 | -3.9551E-04 | 3.6198E-05 | -3.8357E-05 | 8.2957E-06 | -8.4803E-07 | 2.3037E-08 | 9.5226E-10 |
| 10 | -14.9545 | -3.3723E-03 | 1.3953E-04 | -2.1467E-04 | 5.8456E-05 | -9.2725E-06 | 7.5441E-07 | -2.6198E-08 |
| 11 | -65.0103 | -1.3896E-03 | -4.5518E-04 | 7.8302E-05 | -1.3412E-05 | 1.3096E-06 | -6.4807E-08 | 1.273E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.0717 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.5083 for the last distance. There the rays do not meet: they come together
  0.4519 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.53 / 55.8
  the focal length is 1.978 mm and the rays meet; with the printed ones it is 1.979 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 2.6 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
