# Miniature camera lens, 3 elements, 4.19 mm, f/2.54

- lens: US11899168B2/table-3
- source: US11899168B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.19
- f_number: 2.54
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 4.19 mm at f/2.54, with a
half field of 22.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.2211 behind surface 1, as printed in the patent.
- F-number 2.54 (focal length divided by entrance pupil diameter).
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3048 | 0.82 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.0582 | 0.0627 | air | asphere |
| 3 | 3446.9725 | 0.2635 | 1.65 / 23.5 | element 2, asphere |
| 4 | -39.6020 | 1.3902 | air | asphere |
| 5 | -1.6982 | 0.6049 | 1.54 / 55.8 | element 3, asphere |
| 6 | 14.0395 | 0.272 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.2968 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.0104 | 1.79E-02 | -1.38E-01 | 6.59E-01 | -2.78E+00 | 6.42E+00 | -9.24E+00 | 7.51E+00 | -2.97E+00 | 3.49E-01 |
| 2 | 18.9704 | -4.63E-01 | 1.05E+00 | -1.69E+01 | 9.01E+01 | -2.46E+02 | 3.9E+02 | -3.62E+02 | 1.81E+02 | -3.68E+01 |
| 3 | -99 | -1.51E-01 | 1.52E+00 | -1.76E+01 | 9.33E+01 | -2.57E+02 | 4.03E+02 | -3.49E+02 | 1.38E+02 | -9.75E+00 |
| 4 | 99 | 2.25E-01 | 9.92E-01 | -7.62E+00 | 5.18E+01 | -2.1E+02 | 5.36E+02 | -8.5E+02 | 7.75E+02 | -3.11E+02 |
| 5 | -77.7011 | -1.75E+00 | 8.8E+00 | -3.98E+01 | 1.26E+02 | -2.74E+02 | 4.04E+02 | -3.83E+02 | 2.11E+02 | -5.17E+01 |
| 6 | -99 | -3.83E-01 | 8.12E-01 | -1.84E+00 | 2.8E+00 | -2.87E+00 | 1.94E+00 | -8.39E-01 | 2.1E-01 | -2.31E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0717 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5 the focal length is 4.187 mm and the rays meet; with
  the printed ones it is 4.127 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Field: the patent also prints the image height 1.75 mm.
