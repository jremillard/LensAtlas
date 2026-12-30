# Camera lens, 7 elements, 4.271 mm

- lens: US10365456B2/example-3
- source: US10365456B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.271
- f_number: not given
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has 7
elements with 14 aspheric surfaces. The focal length is 4.271 mm, with a half field of 35.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.802 | 0.54 | 1.544 / 56.1 | element 1, asphere |
| 2 | 13.001 | 0.104 | air | asphere |
| 3 | 4.169 | 0.242 | 1.635 / 24 | element 2, asphere |
| 4 | 2.233 | 0.301 | air | asphere |
| 5 | 6.476 | 0.398 | 1.544 / 56.1 | element 3, asphere |
| 6 | -4.982 | 0.347 | air | asphere |
| 7 | -1.252 | 0.24 | 1.635 / 24 | element 4, asphere |
| 8 | -1.895 | 0.164 | air | asphere |
| 9 | -1.547 | 0.242 | 1.544 / 56.1 | element 5, asphere |
| 10 | -1.551 | 0.1 | air | asphere |
| 11 | 2.535 | 0.554 | 1.635 / 24 | element 6, asphere |
| 12 | 2.455 | 0.281 | air | asphere |
| 13 | 2.075 | 0.537 | 1.544 / 56.1 | element 7, asphere |
| 14 | 1.514 | 0.252 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.4E-02 | -1E-03 | -6.4E-02 | 7.3E-02 | -6.9E-02 | 9E-03 |
| 2 | 0 | -1.45E-01 | 2.39E-01 | -3.83E-01 | 2.86E-01 | -1.19E-01 | 1.5E-02 |
| 3 | 0 | -2.58E-01 | 5.24E-01 | -6.39E-01 | 4.77E-01 | -1.7E-01 | 2.1E-02 |
| 4 | -7.719 | -1.2E-01 | 3.31E-01 | -3.48E-01 | 2.2E-01 | -4.5E-02 | 0 |
| 5 | 0 | -1.01E-01 | 1.2E-02 | -2.5E-02 | 2.2E-02 | -2E-02 | 2.2E-02 |
| 6 | 0 | -4.7E-02 | -1.6E-02 | 1.2E-02 | -1.9E-02 | 2.4E-02 | -9E-03 |
| 7 | -2.215 | 2.7E-02 | 2E-02 | -1.9E-02 | 1E-02 | -2E-03 | -2E-03 |
| 8 | -0.619 | -2.5E-02 | 3.2E-02 | -1.1E-02 | -2E-03 | 4E-03 | 1E-03 |
| 9 | 0.052 | 8.1E-02 | 1.4E-02 | 4E-03 | 3E-03 | 1E-03 | 0 |
| 10 | -0.35 | 4.8E-02 | 1.7E-02 | 5E-03 | -4E-03 | 1E-03 | 0 |
| 11 | 0 | -9.2E-02 | -8E-03 | 1.5E-02 | -1E-02 | 2E-03 | 0 |
| 12 | 0 | -1.07E-01 | 1.7E-02 | -4E-03 | 0 | 0 | 0 |
| 13 | -15.289 | -1.54E-01 | 2.2E-02 | 7E-03 | -3E-03 | 0 | 0 |
| 14 | -8.51 | -8.9E-02 | 2.3E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.271 | mm | 0.0171 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.085 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The stop was added in the second check from the text of the patent.
- The patent prints the 12th-order term of surface 3 as 0.170. The minus sign is missing: examples 2
  and 5 have -0.170 and -0.171, and with it the blur is three to four times smaller. Some blur is
  left; with three printed decimals other misprints cannot be settled.
- The focal length is printed in the text; the half field is half of the angle ANG that follows from
  condition 8 of Table 15 (ANG divided by the focal length).
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 14 were missing or had been read wrongly.
