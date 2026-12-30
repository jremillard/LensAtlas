# Miniature camera lens, 3 elements, 4.22 mm, f/2.54

- lens: US11899168B2/table-7
- source: US11899168B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.22
- f_number: 2.54
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 4.22 mm at f/2.54, with a
half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.2231 behind surface 1, as printed in the patent.
- F-number 2.54 (focal length divided by entrance pupil diameter).
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2983 | 0.8149 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.0272 | 0.0608 | air | asphere |
| 3 | 9.0244 | 0.2532 | 1.65 / 23.5 | element 2, asphere |
| 4 | 9.4780 | 1.396 | air | asphere |
| 5 | -1.7714 | 0.5902 | 1.54 / 55.8 | element 3, asphere |
| 6 | 10.8914 | 0.275 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.2998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.0421 | 1.1E-02 | -2.9E-02 | -2.41E-01 | 1.46E+00 | -6.07E+00 | 1.39E+01 | -1.87E+01 | 1.37E+01 | -4.16E+00 |
| 2 | 18.8821 | -4.14E-01 | 4.9E-01 | -1.32E+01 | 7.97E+01 | -2.39E+02 | 4.19E+02 | -4.4E+02 | 2.59E+02 | -6.57E+01 |
| 3 | 72.6258 | -8.33E-02 | 1.07E+00 | -1.61E+01 | 9.36E+01 | -2.81E+02 | 4.95E+02 | -5.11E+02 | 2.83E+02 | -6.26E+01 |
| 4 | -56.4106 | 2.68E-01 | 1.52E+00 | -1.56E+01 | 1.11E+02 | -4.78E+02 | 1.31E+03 | -2.2E+03 | 2.09E+03 | -8.56E+02 |
| 5 | -99 | -1.82E+00 | 9.66E+00 | -4.48E+01 | 1.43E+02 | -3.07E+02 | 4.39E+02 | -3.98E+02 | 2.08E+02 | -4.73E+01 |
| 6 | 53.6574 | -4.18E-01 | 8.97E-01 | -2.13E+00 | 3.4E+00 | -3.6E+00 | 2.5E+00 | -1.09E+00 | 2.72E-01 | -2.95E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0723 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 4.218 mm and the rays meet; with
  the printed ones it is 4.156 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Field: the patent also prints the image height 1.75 mm.
