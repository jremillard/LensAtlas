# Miniature camera lens, 6 elements, 4.12 mm, f/1.99

- lens: US11187875B2/example-1
- source: US11187875B2
- example: Example 1, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 1.99
- half_field_deg: 41.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Telescopic optical
imaging system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.12 mm at f/1.99,
with a half field of 41.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.99 (focal length divided by entrance pupil diameter).
- Half field: 41.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4366 | 0.6149 | 1.546 / 56.11 | element 1, asphere |
| 2 | 6.0246 | 0.0637 | air | asphere |
| 3 | 32.9400 | 0.23 | 1.667 / 20.35 | element 2, asphere |
| 4 | 5.5563 | 0.2053 | air | asphere |
| 5 | 6.3389 | 0.303 | 1.546 / 56.11 | element 3, asphere |
| 6 | 11.4580 | 0.3174 | air | asphere |
| 7 | 188.5888 | 0.25 | 1.667 / 20.35 | element 4, asphere |
| 8 | 13.9623 | 0.3471 | air | asphere |
| 9 | 12.9145 | 0.6132 | 1.656 / 21.53 | element 5, asphere |
| 10 | 5.8164 | 0.1 | air | asphere |
| 11 | 1.6520 | 0.5937 | 1.536 / 55.65 | element 6, asphere |
| 12 | 1.4482 | 0.198 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.20 | filter or cover glass |
| 14 | infinity | 0.7087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.328 | 5E-03 | 5E-03 | 3.9E-02 | -2.36E-01 | 4.34E-01 | -3.77E-01 | 1.14E-01 | 0 |
| 2 | 0.979 | -4.7E-02 | -1.03E-01 | 4.2E-01 | -9.94E-01 | 1.244E+00 | -7.8E-01 | 1.93E-01 | 0 |
| 3 | -0.947 | -1E-02 | -5.9E-02 | 4.88E-01 | -1.14E+00 | 1.402E+00 | -7.93E-01 | 1.72E-01 | 0 |
| 4 | 1 | 1.8E-02 | 1.15E-01 | -3.3E-01 | 9.97E-01 | -1.581E+00 | 1.199E+00 | -1.94E-01 | 0 |
| 5 | -1 | -1.01E-01 | 3.22E-01 | -2.074E+00 | 6.309E+00 | -1.0659E+01 | 9.231E+00 | -3.033E+00 | 0 |
| 6 | 0 | -4.8E-02 | -1.33E-01 | 5.89E-01 | -1.932E+00 | 3.328E+00 | -2.982E+00 | 1.152E+00 | 0 |
| 7 | 0.953 | -1.04E-01 | -2.07E-01 | 5.88E-01 | -5.73E-01 | -5.56E-01 | 1.608E+00 | -1.287E+00 | 3.64E-01 |
| 8 | 13.443 | -8.5E-02 | -2.93E-01 | 7.96E-01 | -1.059E+00 | 7.62E-01 | -2.76E-01 | 3.9E-02 | 0 |
| 9 | 2.121 | 7.7E-02 | -3.59E-01 | 4.31E-01 | -3.2E-01 | 1.26E-01 | -2.1E-02 | 1E-03 | 0 |
| 10 | -14.908 | -8.7E-02 | 1.1E-02 | 1.9E-02 | -2E-02 | 8E-03 | -2E-03 | 0 | 0 |
| 11 | -2.928 | -4.12E-01 | 2.42E-01 | -7.7E-02 | 1E-02 | -2E-03 | 0 | 0 | 0 |
| 12 | -1.005 | -3.21E-01 | 1.79E-01 | -7.6E-02 | 2E-02 | -4E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0175 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 5.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Stop: the patent says that the stop is between the first and the second lens and prints no
  distance. It is taken at the first surface of the second lens.
