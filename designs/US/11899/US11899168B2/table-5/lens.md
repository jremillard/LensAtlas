# Miniature camera lens, 3 elements, 4.22 mm, f/2.54

- lens: US11899168B2/table-5
- source: US11899168B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.22
- f_number: 2.54
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 4.22 mm at f/2.54, with a
half field of 22.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.2206 behind surface 1, as printed in the patent.
- F-number 2.54 (focal length divided by entrance pupil diameter).
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2988 | 0.8132 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.0298 | 0.0607 | air | asphere |
| 3 | 8.7303 | 0.2513 | 1.65 / 23.5 | element 2, asphere |
| 4 | 10.8686 | 1.3741 | air | asphere |
| 5 | -1.4503 | 0.6864 | 1.54 / 55.8 | element 3, asphere |
| 6 | -4543.3929 | 0.2447 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.2673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.0649 | 6.96E-03 | 3.25E-02 | -7.79E-01 | 4.19E+00 | -1.47E+01 | 3.07E+01 | -3.86E+01 | 2.67E+01 | -7.82E+00 |
| 2 | 18.8187 | -4.24E-01 | 6.39E-01 | -1.38E+01 | 7.99E+01 | -2.35E+02 | 4.07E+02 | -4.25E+02 | 2.48E+02 | -6.27E+01 |
| 3 | 74.763 | -9.77E-02 | 1.3E+00 | -1.71E+01 | 9.59E+01 | -2.84E+02 | 4.95E+02 | -5.12E+02 | 2.86E+02 | -6.51E+01 |
| 4 | -47.7342 | 2.97E-01 | 7.85E-01 | -6.52E+00 | 4.58E+01 | -1.93E+02 | 5.23E+02 | -8.9E+02 | 8.71E+02 | -3.71E+02 |
| 5 | -96.646 | -2.48E+00 | 1.65E+01 | -8.75E+01 | 3.09E+02 | -7.26E+02 | 1.11E+03 | -1.07E+03 | 5.82E+02 | -1.38E+02 |
| 6 | 99 | -2.91E-01 | 5.96E-01 | -1.47E+00 | 2.34E+00 | -2.41E+00 | 1.59E+00 | -6.54E-01 | 1.52E-01 | -1.54E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0676 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 4.222 mm and the rays meet; with
  the printed ones it is 4.16 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Field: the patent also prints the image height 1.75 mm.
