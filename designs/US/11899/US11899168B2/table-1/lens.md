# Miniature camera lens, 3 elements, 4.21 mm, f/2.57

- lens: US11899168B2/table-1
- source: US11899168B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.21
- f_number: 2.57
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 4.21 mm at f/2.57, with a
half field of 21.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.1728 behind surface 1, as printed in the patent.
- F-number 2.57 (focal length divided by entrance pupil diameter).
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4145 | 0.6163 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.7232 | 0.0661 | air | asphere |
| 3 | 7.4779 | 0.23 | 1.65 / 23.5 | element 2, asphere |
| 4 | 14.0183 | 1.7955 | air | asphere |
| 5 | 8.1546 | 0.2817 | 1.54 / 55.8 | element 3, asphere |
| 6 | 1.3354 | 0.3403 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.3651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.467 | 7.35E-03 | -9.15E-02 | 1.68E-01 | -1.12E+00 | 2.55E+00 | -3.2E+00 | 1.08E+00 | 1.61E+00 | -1.21E+00 |
| 2 | 16.7807 | -4.36E-01 | 7.78E-01 | -1.39E+01 | 7.99E+01 | -2.42E+02 | 4.4E+02 | -4.92E+02 | 3.13E+02 | -8.76E+01 |
| 3 | 72.6815 | -1.65E-01 | 1.03E+00 | -1.34E+01 | 7.6E+01 | -2.21E+02 | 3.74E+02 | -3.76E+02 | 2.08E+02 | -4.91E+01 |
| 4 | 27.7518 | 1.69E-01 | 5.69E-01 | -3.86E+00 | 2.09E+01 | -5.43E+01 | 6.13E+01 | 7.37E+00 | -7.58E+01 | 4.73E+01 |
| 5 | 52.6033 | -1.55E+00 | 1.01E+01 | -6.34E+01 | 2.45E+02 | -5.94E+02 | 9.09E+02 | -8.52E+02 | 4.45E+02 | -9.96E+01 |
| 6 | -91.952 | 4.44E-01 | -3.37E+00 | 9.14E+00 | -1.51E+01 | 1.61E+01 | -1.09E+01 | 4.56E+00 | -1.07E+00 | 1.06E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0664 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 4.212 mm and the rays meet; with
  the printed ones it is 4.152 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Field: the patent also prints the image height 1.75 mm.
