# Telephoto lens, 7 elements, 19.19 mm, f/3.146

- lens: US11940599B2/table-17
- source: US11940599B2
- example: Table 17, TABLE-US-00017 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.19
- f_number: 3.146
- half_field_deg: 7.635
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements and 10 aspheric surfaces. The focal length is 19.19 mm at f/3.146, with a half
field of 7.635 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 3.146 (focal length divided by entrance pupil diameter).
- Half field: 7.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.722 / 29.500 | element 1 |
| 2 | infinity | 4 | 1.722 / 29.500 | element 2 |
| 3 | infinity | 0.5 | air |  |
| 4 | 3.9156 | 2.2691 | 1.536 / 55.656 | element 3, asphere |
| 5 | -15.1821 | 0.03 | air | asphere |
| 6 | -34.1363 | 0.6512 | 1.667 / 20.353 | element 4, asphere |
| 7 | -36.2524 | 0.2068 | air | asphere |
| 8 | -5.5565 | 0.3 | 1.645 / 23.528 | element 5, asphere |
| 9 | 7.5663 | 0.4942 | air | asphere |
| 10 | 9.5108 | 1 | 1.667 / 20.353 | element 6, asphere |
| 11 | -18.7957 | 0.3891 | air | asphere |
| 12 | -2.4862 | 0.3 | 1.536 / 55.656 | element 7, asphere |
| 13 | -3.6938 | 3 | air | asphere |
| 14 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 15 | infinity | 8.4226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.0562 | -1.03E-16 | 2.1E-16 | -1.89E-16 | 9.61E-17 | -2.95E-17 | 5.53E-18 | -6.12E-19 | 3.68E-20 | -9.22E-22 |
| 5 | 9.56 | 6.94E-03 | -1.51E-03 | 2.61E-04 | -4.26E-05 | 5.9E-06 | -5.11E-07 | 2.46E-08 | -6.08E-10 | 6.01E-12 |
| 6 | 45.7 | 9.61E-03 | -1.73E-03 | 4.74E-04 | -3.03E-04 | 1.06E-04 | -2.07E-05 | 2.34E-06 | -1.44E-07 | 3.7E-09 |
| 7 | -5.21 | 9.07E-03 | -2.3E-04 | 1.93E-04 | -9.76E-04 | 4.57E-04 | -9.85E-05 | 1.16E-05 | -7.35E-07 | 1.97E-08 |
| 8 | -15.5 | 7.88E-03 | 1.09E-03 | -1.13E-03 | 1.67E-04 | 1.51E-05 | -6.06E-06 | 6.05E-07 | -2.62E-08 | 4.25E-10 |
| 9 | 10.6 | 4.87E-03 | -1.94E-04 | 1E-03 | -2.99E-04 | 3.86E-05 | -2.67E-06 | 1.04E-07 | -2.14E-09 | 1.82E-11 |
| 10 | 17 | -9.16E-03 | 5.46E-04 | 7.7E-04 | -5.3E-04 | 1.47E-04 | -2.07E-05 | 9.74E-07 | 6.21E-08 | -5.54E-09 |
| 11 | 59 | 3.12E-15 | -1.82E-14 | 3.69E-14 | -3.92E-14 | 2.53E-14 | -1.03E-14 | 2.59E-15 | -3.66E-16 | 2.21E-17 |
| 12 | -0.331 | 3.69E-02 | -3.9E-03 | 3.55E-04 | -2.04E-05 | 7.4E-07 | -1.7E-08 | 2.42E-10 | -1.96E-12 | 7.02E-15 |
| 13 | -0.689 | 3.12E-02 | -3.31E-03 | 1.21E-04 | -2.31E-06 | 2.6E-08 | -1.79E-10 | 7.44E-13 | -2.22E-15 | 3.02E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.19 | mm | 0.0768 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 23 prints the F-number, the full field and the image height 2.60. The 91.15 degrees there
  are the angle 2θ of the prism, not the field.
