# Telephoto lens, 7 elements, 15.35 mm, f/3.838

- lens: US11940599B2/table-11
- source: US11940599B2
- example: Table 11, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.35
- f_number: 3.838
- half_field_deg: 9.534
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements and 10 aspheric surfaces. The focal length is 15.35 mm at f/3.838, with a half
field of 9.534 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 3.838 (focal length divided by entrance pupil diameter).
- Half field: 9.534 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.7 | 1.722 / 29.500 | element 1 |
| 2 | infinity | 2.7 | 1.722 / 29.500 | element 2 |
| 3 | infinity | 0.05 | air |  |
| 4 | 3.2465 | 1.9937 | 1.536 / 55.656 | element 3, asphere |
| 5 | -10.7362 | 0.03 | air | asphere |
| 6 | -12.6954 | 0.6617 | 1.667 / 20.353 | element 4, asphere |
| 7 | -3.6780 | 0.077 | air | asphere |
| 8 | -2.5204 | 0.4051 | 1.645 / 23.528 | element 5, asphere |
| 9 | 5.9253 | 0.4383 | air | asphere |
| 10 | 8.5076 | 1 | 1.667 / 20.353 | element 6, asphere |
| 11 | -69.1720 | 0.1972 | air | asphere |
| 12 | -4.2792 | 1 | 1.536 / 55.656 | element 7, asphere |
| 13 | -8.1054 | 3.2485 | air | asphere |
| 14 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 15 | infinity | 5.047 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.129 | -3.21E-16 | 1.96E-15 | -4.25E-15 | 4.54E-15 | -2.71E-15 | 9.48E-16 | -1.92E-16 | 2.07E-17 | -9.07E-19 |
| 5 | 4.89 | 2.03E-02 | -3.46E-03 | -3.47E-04 | 2.66E-04 | -4.82E-05 | 4.4E-06 | -2.22E-07 | 5.94E-09 | -6.57E-11 |
| 6 | 7.73 | 2.12E-02 | -9.94E-03 | 1.43E-02 | -1.5E-02 | 8.98E-03 | -3.23E-03 | 6.89E-04 | -7.98E-05 | 3.84E-06 |
| 7 | -42.5 | -3.81E-02 | 6.65E-02 | -1.12E-02 | -4.09E-02 | 4.13E-02 | -1.92E-02 | 4.92E-03 | -6.75E-04 | 3.89E-05 |
| 8 | -22.4 | -4.74E-02 | 1.2E-01 | -1.05E-01 | 5.14E-02 | -1.45E-02 | 2.37E-03 | -2.11E-04 | 8.82E-06 | -1.03E-07 |
| 9 | 12.3 | 2.63E-02 | -2.23E-02 | 6.61E-03 | -9.56E-04 | 7.15E-05 | -2.18E-06 | -4.16E-08 | 4.61E-09 | -8.93E-11 |
| 10 | 30.7 | -1.82E-02 | 3.02E-03 | -3.39E-03 | 6.39E-04 | 4.6E-04 | -4.71E-04 | 1.6E-04 | -2.33E-05 | 1.25E-06 |
| 11 | 59 | 5.36E-14 | -1.01E-12 | 6.95E-12 | -2.39E-11 | 4.68E-11 | -5.43E-11 | 3.7E-11 | -1.37E-11 | 2.11E-12 |
| 12 | 5.45 | -2.3E-03 | 6.09E-04 | -5.73E-05 | 3.17E-06 | -1.05E-07 | 2.12E-09 | -4.47E-11 | 7.1E-12 | -1.02E-12 |
| 13 | 12.6 | -2.57E-03 | -6.92E-05 | 1.19E-05 | -4.35E-07 | 7.96E-09 | -8.09E-11 | -7.7E-13 | 4.28E-13 | -5.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.35 | mm | 0.0614 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 20 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- Table 23 prints the F-number, the full field and the image height 2.60. The 91.15 degrees there
  are the angle 2θ of the prism, not the field.
