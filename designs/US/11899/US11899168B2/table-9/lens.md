# Miniature camera lens, 3 elements, 4.23 mm, f/2.54

- lens: US11899168B2/table-9
- source: US11899168B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.23
- f_number: 2.54
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 4.23 mm at f/2.54, with a
half field of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.2249 behind surface 1, as printed in the patent.
- F-number 2.54 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2981 | 0.814 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.0219 | 0.0609 | air | asphere |
| 3 | 9.4141 | 0.2541 | 1.65 / 23.5 | element 2, asphere |
| 4 | 9.6664 | 1.4136 | air | asphere |
| 5 | -1.7973 | 0.5591 | 1.54 / 55.8 | element 3, asphere |
| 6 | 9.4038 | 0.2792 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.0304 | 1.15E-02 | -3.62E-02 | -1.7E-01 | 1.09E+00 | -4.9E+00 | 1.17E+01 | -1.61E+01 | 1.2E+01 | -3.7E+00 |
| 2 | 18.9117 | -4.14E-01 | 3.82E-01 | -1.22E+01 | 7.51E+01 | -2.26E+02 | 3.97E+02 | -4.17E+02 | 2.43E+02 | -6.15E+01 |
| 3 | 70.2309 | -8.48E-02 | 8.83E-01 | -1.42E+01 | 8.42E+01 | -2.5E+02 | 4.26E+02 | -4.13E+02 | 2.03E+02 | -3.53E+01 |
| 4 | -84.9187 | 2.74E-01 | 1.27E+00 | -1.26E+01 | 8.85E+01 | -3.72E+02 | 9.78E+02 | -1.58E+03 | 1.43E+03 | -5.63E+02 |
| 5 | -99 | -1.76E+00 | 8.56E+00 | -3.72E+01 | 1.12E+02 | -2.28E+02 | 3.12E+02 | -2.71E+02 | 1.36E+02 | -2.99E+01 |
| 6 | 47.4079 | -4.43E-01 | 8.13E-01 | -1.66E+00 | 2.33E+00 | -2.24E+00 | 1.47E+00 | -6.36E-01 | 1.65E-01 | -1.96E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0713 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 4.23 mm and the rays meet; with
  the printed ones it is 4.167 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Field: the patent also prints the image height 1.75 mm.
