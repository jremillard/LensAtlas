# Telephoto lens, 7 elements, 17 mm, f/2.787

- lens: US11940599B2/table-13
- source: US11940599B2
- example: Table 13, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 2.787
- half_field_deg: 8.633
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 2.787 (focal length divided by entrance pupil diameter).
- Half field: 8.633 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.722 / 29.500 | element 1 |
| 2 | infinity | 4 | 1.722 / 29.500 | element 2 |
| 3 | infinity | 0.5 | air |  |
| 4 | 4.4338 | 2 | 1.536 / 55.656 | element 3, asphere |
| 5 | -29.4907 | 0.03 | air | asphere |
| 6 | 95.2500 | 1.0444 | 1.667 / 20.353 | element 4, asphere |
| 7 | -4.0179 | 0.1833 | air | asphere |
| 8 | -2.5361 | 0.6087 | 1.667 / 20.353 | element 5, asphere |
| 9 | 5.8198 | 0.4428 | air | asphere |
| 10 | 7.7905 | 1 | 1.667 / 20.353 | element 6, asphere |
| 11 | -32.3495 | 0.8958 | air | asphere |
| 12 | -3.2650 | 1 | 1.536 / 55.656 | element 7, asphere |
| 13 | -4.0670 | 8 | air | asphere |
| 14 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 15 | infinity | 1.6172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.0505 | 1.77E-16 | -4.51E-16 | 4.41E-16 | -2.23E-16 | 6.48E-17 | -1.13E-17 | 1.17E-18 | -6.62E-20 | 1.58E-21 |
| 5 | 51.3 | 1.23E-02 | -4.04E-03 | 8.99E-04 | -1.29E-04 | 1.17E-05 | -6.51E-07 | 2.17E-08 | -3.92E-10 | 2.94E-12 |
| 6 | -59 | 9.68E-03 | -5.25E-03 | 2.6E-03 | -9E-04 | 2.05E-04 | -3.04E-05 | 2.8E-06 | -1.47E-07 | 3.37E-09 |
| 7 | -25.7 | 4.8E-04 | 3.62E-03 | 2.35E-03 | -2.6E-03 | 9.61E-04 | -1.9E-04 | 2.16E-05 | -1.33E-06 | 3.47E-08 |
| 8 | -13 | 1.96E-02 | -1.96E-03 | 8.78E-04 | -1.21E-03 | 5.38E-04 | -1.19E-04 | 1.45E-05 | -9.34E-07 | 2.5E-08 |
| 9 | 5.06 | 3.87E-02 | -1.94E-02 | 5.16E-03 | -8.92E-04 | 1.02E-04 | -7.42E-06 | 3.3E-07 | -8.08E-09 | 8.34E-11 |
| 10 | 10.3 | -9.42E-03 | 6.49E-03 | -5.45E-03 | 2.85E-03 | -9.95E-04 | 2.24E-04 | -3.08E-05 | 2.32E-06 | -7.2E-08 |
| 11 | -35.3 | -4.29E-16 | 4.44E-15 | -1.2E-14 | 1.66E-14 | -1.32E-14 | 6.18E-15 | -1.68E-15 | 2.45E-16 | -1.48E-17 |
| 12 | 0.444 | 2.56E-03 | 8.35E-05 | 7.86E-06 | -4.84E-07 | 1.93E-09 | 4.07E-10 | -1.13E-11 | 1.21E-13 | -4.8E-16 |
| 13 | 0.441 | 1.74E-03 | 4.89E-05 | -2.97E-06 | 6.05E-08 | -6.95E-10 | 4.95E-12 | -2.21E-14 | 7.61E-17 | -1.17E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.633 deg | 2.6 | mm | 0.026 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
