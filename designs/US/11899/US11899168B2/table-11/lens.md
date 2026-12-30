# Miniature camera lens, 3 elements, 4.19 mm, f/2.54

- lens: US11899168B2/table-11
- source: US11899168B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.19
- f_number: 2.54
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 4.19 mm at f/2.54, with a
half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.1772 behind surface 1, as printed in the patent.
- F-number 2.54 (focal length divided by entrance pupil diameter).
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4148 | 0.5736 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.7127 | 0.0671 | air | asphere |
| 3 | 7.4779 | 0.23 | 1.65 / 23.5 | element 2, asphere |
| 4 | 15.7206 | 1.827 | air | asphere |
| 5 | 9.2538 | 0.3397 | 1.54 / 55.8 | element 3, asphere |
| 6 | 1.2502 | 0.3063 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.3451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.5642 | 1.05E-02 | -1.04E-01 | 1.66E-01 | -1.21E+00 | 3.27E+00 | -5.78E+00 | 5.56E+00 | -2.11E+00 | -6.3E-03 |
| 2 | 16.881 | -4.11E-01 | 6.23E-01 | -1.39E+01 | 8.67E+01 | -2.8E+02 | 5.41E+02 | -6.39E+02 | 4.26E+02 | -1.24E+02 |
| 3 | 74.5134 | -1.66E-01 | 1.09E+00 | -1.56E+01 | 9.61E+01 | -3.09E+02 | 5.92E+02 | -6.86E+02 | 4.46E+02 | -1.26E+02 |
| 4 | -91.7235 | 1.84E-01 | 1.58E-01 | -9.23E-01 | 9.66E+00 | -3.14E+01 | 4.55E+01 | -2.07E+01 | -1.35E+01 | 1.22E+01 |
| 5 | 68.6809 | -1.31E+00 | 8.46E+00 | -5.06E+01 | 1.84E+02 | -4.21E+02 | 6.05E+02 | -5.32E+02 | 2.61E+02 | -5.46E+01 |
| 6 | -98.8112 | 5.09E-01 | -2.85E+00 | 6.53E+00 | -9.22E+00 | 8.3E+00 | -4.74E+00 | 1.65E+00 | -3.17E-01 | 2.54E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0749 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 4.187 mm and the rays meet; with
  the printed ones it is 4.123 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Field: the patent also prints the image height 1.75 mm.
