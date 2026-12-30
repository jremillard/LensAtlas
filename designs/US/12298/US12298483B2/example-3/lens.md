# Miniature camera lens, 7 elements, 4.271 mm

- lens: US12298483B2/example-3
- source: US12298483B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.271
- f_number: not given
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics from a patent on lens modules for telephones.
It has 7 elements and 14 aspheric surfaces. The focal length is 4.271 mm, with a half field of 35.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | 1.802 | 0.54 | 1.544 / 56.1 | element 1, asphere |
| 3 | 13.001 | 0.104 | air | asphere |
| 4 | 4.169 | 0.242 | 1.635 / 24 | element 2, asphere |
| 5 | 2.233 | 0.301 | air | asphere |
| 6 | 6.476 | 0.398 | 1.544 / 56.1 | element 3, asphere |
| 7 | -4.982 | 0.347 | air | asphere |
| 8 | -1.252 | 0.24 | 1.635 / 24 | element 4, asphere |
| 9 | -1.895 | 0.164 | air | asphere |
| 10 | -1.547 | 0.242 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.551 | 0.1 | air | asphere |
| 12 | 2.535 | 0.554 | 1.635 / 24 | element 6, asphere |
| 13 | 2.455 | 0.281 | air | asphere |
| 14 | 2.075 | 0.537 | 1.544 / 56.1 | element 7, asphere |
| 15 | 1.514 | 0.252 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.4E-02 | -1E-03 | -6.4E-02 | 7.3E-02 | -6.9E-02 | 9E-03 |
| 3 | 0 | -1.45E-01 | 2.39E-01 | -3.83E-01 | 2.86E-01 | -1.19E-01 | 1.5E-02 |
| 4 | 0 | -2.58E-01 | 5.24E-01 | -6.39E-01 | 4.77E-01 | -1.7E-01 | 2.1E-02 |
| 5 | -7.719 | -1.2E-01 | 3.31E-01 | -3.48E-01 | 2.2E-01 | -4.6E-02 | 0 |
| 6 | 0 | -1.01E-01 | 1.2E-02 | -2.3E-02 | 2.2E-02 | -2E-02 | 2.2E-02 |
| 7 | 0 | -4.7E-02 | -1.6E-02 | 1.2E-02 | -1.9E-02 | 2.4E-02 | -9E-03 |
| 8 | -2.215 | -2.7E-02 | 2E-02 | -1.9E-02 | 1E-02 | -2E-03 | -2E-03 |
| 9 | -0.619 | -2.3E-02 | 3.2E-02 | -1.1E-02 | -2E-03 | 4E-03 | 1E-03 |
| 10 | 0.052 | 5.1E-02 | 1.4E-02 | 4E-03 | 3E-03 | 1E-03 | 0 |
| 11 | -0.35 | 4.8E-02 | 1.7E-02 | 3E-03 | -4E-03 | 1E-03 | 0 |
| 12 | 0 | -9.2E-02 | -8E-03 | 1.5E-02 | -1E-02 | 2E-03 | 0 |
| 13 | 0 | -1.07E-01 | 1.7E-02 | -4E-03 | 0 | 0 | 0 |
| 14 | -15.289 | -1.34E-01 | 2.2E-02 | 7E-03 | -3E-03 | 0 | 0 |
| 15 | -8.51 | -8.9E-02 | 2.3E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.271 | mm | 0.0171 | printed | lens table of Example 3 in text.md |
| f_e1 | focal length of element 1 |  | 3.782 | mm | 0.038 | printed | text of example 3 |
| f_e2 | focal length of element 2 |  | -7.96 | mm | 0.08 | printed | text of example 3 |
| f_e3 | focal length of element 3 |  | 5.239 | mm | 0.052 | printed | text of example 3 |
| f_e4 | focal length of element 4 |  | -6.79 | mm | 0.068 | printed | text of example 3 |
| f_e5 | focal length of element 5 |  | 53.775 | mm | 0.538 | printed | text of example 3 |
| f_e6 | focal length of element 6 |  | 72.888 | mm | 0.729 | printed | text of example 3 |
| f_e7 | focal length of element 7 |  | -15.543 | mm | 0.155 | printed | text of example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own (ST) in front of the first lens, so the numbers of the surfaces here
  are one higher than in the table.
- The half field is half of ANG, from ANG/f in table 15.
- The aspheric terms are printed with three decimals only, so rays far from the axis do not meet
  exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
