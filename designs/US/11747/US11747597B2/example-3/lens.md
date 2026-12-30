# Miniature camera lens, 6 elements, 4.11 mm, f/1.98

- lens: US11747597B2/example-3
- source: US11747597B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 1.98
- half_field_deg: 41.625
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Telescopic optical
imaging system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.11 mm at f/1.98,
with a half field of 41.625 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3. The text puts it between the first and the second lens.
- F-number 1.98 (focal length divided by entrance pupil diameter).
- Half field: 41.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4467 | 0.6342 | 1.545 / 56.11 | element 1, asphere |
| 2 | 6.2504 | 0.052 | air | asphere |
| 3 | 31.5159 | 0.23 | 1.667 / 20.35 | element 2, asphere |
| 4 | 5.5384 | 0.2113 | air | asphere |
| 5 | 6.2696 | 0.2975 | 1.546 / 56.11 | element 3, asphere |
| 6 | 10.9247 | 0.3253 | air | asphere |
| 7 | -146.5455 | 0.26 | 1.667 / 20.35 | element 4, asphere |
| 8 | 15.3654 | 0.3375 | air | asphere |
| 9 | 11.4177 | 0.5972 | 1.656 / 21.53 | element 5, asphere |
| 10 | 5.3366 | 0.1 | air | asphere |
| 11 | 1.5986 | 0.59 | 1.536 / 55.65 | element 6, asphere |
| 12 | 1.4332 | 0.198 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.20 | filter or cover glass |
| 14 | infinity | 0.7107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.334 | 4E-03 | 1.5E-02 | 1E-03 | -1.29E-01 | 2.76E-01 | -2.6E-01 | 8E-02 | 0 |
| 2 | 0.979 | -4.5E-02 | -1.64E-01 | 6.4E-01 | -1.34E+00 | 1.515E+00 | -8.69E-01 | 1.97E-01 | 0 |
| 3 | -0.947 | -7E-03 | -8.3E-02 | 5.58E-01 | -1.162E+00 | 1.24E+00 | -5.65E-01 | 7.9E-02 | 0 |
| 4 | 1 | 2.3E-02 | 8.2E-02 | -1.17E-01 | 2.55E-01 | -2.92E-01 | 7.8E-02 | 1.81E-01 | 0 |
| 5 | -1 | -9.6E-02 | 2.81E-01 | -1.902E+00 | 5.899E+00 | -1.0097E+01 | 8.803E+00 | -2.899E+00 | 0 |
| 6 | 0 | -5.2E-02 | -1.03E-01 | 4.55E-01 | -1.604E+00 | 2.896E+00 | -2.703E+00 | 1.086E+00 | 0 |
| 7 | 0.953 | -1.09E-01 | -1.8E-01 | 4.9E-01 | -2.61E-01 | -1.271E+00 | 2.562E+00 | -1.948E+00 | 5.46E-01 |
| 8 | 13.443 | -8.8E-02 | -2.74E-01 | 7.49E-01 | -9.97E-01 | 7.15E-01 | -2.58E-01 | 3.6E-02 | 0 |
| 9 | 2.121 | 8.4E-02 | -3.82E-01 | 4.78E-01 | -3.8E-01 | 1.59E-01 | -3.2E-02 | 2E-03 | 0 |
| 10 | -14.908 | -9.2E-02 | 1.5E-02 | 1.9E-02 | -2.2E-02 | 9E-03 | -2E-03 | 0 | 0 |
| 11 | -2.897 | -4.24E-01 | 2.48E-01 | -7.7E-02 | 1E-02 | -2E-03 | 0 | 0 | 0 |
| 12 | -1.007 | -3.28E-01 | 1.85E-01 | -8E-02 | 2E-02 | -5E-03 | 1E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
