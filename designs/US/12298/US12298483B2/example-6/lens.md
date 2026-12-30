# Miniature camera lens, 7 elements, 4.165 mm

- lens: US12298483B2/example-6
- source: US12298483B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.165
- f_number: not given
- half_field_deg: 38.83
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics from a patent on lens modules for telephones.
It has 7 elements and 14 aspheric surfaces. The focal length is 4.165 mm, with a half field of 38.83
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
- Half field: 38.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | 2.143 | 0.439 | 1.544 / 56.1 | element 1, asphere |
| 3 | -51.915 | 0.111 | air | asphere |
| 4 | -52.701 | 0.224 | 1.635 / 24 | element 2, asphere |
| 5 | 6.117 | 0.345 | air | asphere |
| 6 | 4.745 | 0.289 | 1.544 / 56.1 | element 3, asphere |
| 7 | 4.527 | 0.196 | air | asphere |
| 8 | 6.434 | 0.31 | 1.635 / 24 | element 4, asphere |
| 9 | 7.057 | 0.252 | air | asphere |
| 10 | -4.163 | 0.578 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.287 | 0.194 | air | asphere |
| 12 | -1.732 | 0.3 | 1.635 / 24 | element 6, asphere |
| 13 | -2.448 | 0.221 | air | asphere |
| 14 | 2.768 | 0.664 | 1.544 / 56.1 | element 7, asphere |
| 15 | 1.208 | 0.489 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter |
| 17 | infinity | 0.515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2E-02 | 1.7E-02 | -7.8E-02 | 8.5E-02 | -4.3E-02 | -1.9E-02 |
| 3 | 0 | -1.29E-01 | 2.21E-01 | -2.88E-01 | 2.5E-01 | -2.05E-01 | 6.4E-02 |
| 4 | 0 | -2.33E-01 | 5.16E-01 | -6.21E-01 | 4.17E-01 | -2E-01 | 4.9E-02 |
| 5 | -75 | -1.46E-01 | 3.12E-01 | -3.76E-01 | 1.97E-01 | -4.7E-02 | 0 |
| 6 | 0 | -1.23E-01 | 1.7E-02 | -3.1E-02 | 7E-03 | -1.9E-02 | 9E-03 |
| 7 | 0 | -1.05E-01 | -4E-03 | -6E-03 | -2.8E-02 | 1.7E-02 | -7E-03 |
| 8 | -50 | -1.41E-01 | 1.4E-02 | -2.7E-02 | 4E-03 | 0 | -2E-03 |
| 9 | 25 | -1.21E-01 | 0 | -8E-03 | -1E-03 | 2E-03 | 0 |
| 10 | 7.02 | 3.7E-02 | -2.9E-02 | -2E-03 | 2E-03 | 3E-03 | 0 |
| 11 | -0.33 | 5.9E-02 | 1.2E-02 | -1E-03 | 0 | 3E-03 | 0 |
| 12 | 0 | 4.2E-02 | -2E-03 | 1.7E-02 | -9E-03 | 2E-03 | 0 |
| 13 | 0 | 1.6E-02 | 6E-03 | 0 | 1E-03 | 0 | 0 |
| 14 | -24.215 | -7.4E-02 | 4E-03 | 5E-03 | -1E-03 | 0 | 0 |
| 15 | -4.495 | -5.2E-02 | 1.3E-02 | -2E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.165 | mm | 0.0167 | printed | lens table of Example 6 in text.md |
| f_e1 | focal length of element 1 |  | 3.794 | mm | 0.038 | printed | text of example 6 |
| f_e2 | focal length of element 2 |  | -8.619 | mm | 0.086 | printed | text of example 6 |
| f_e3 | focal length of element 3 |  | -341.847 | mm | 10.25541 | printed | text of example 6 |
| f_e4 | focal length of element 4 |  | 96.237 | mm | 0.962 | printed | text of example 6 |
| f_e5 | focal length of element 5 |  | 3.198 | mm | 0.032 | printed | text of example 6 |
| f_e6 | focal length of element 6 |  | -11.131 | mm | 0.111 | printed | text of example 6 |
| f_e7 | focal length of element 7 |  | -4.635 | mm | 0.046 | printed | text of example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own (ST) in front of the first lens, so the numbers of the surfaces here
  are one higher than in the table.
- The half field is half of ANG, from ANG/f in table 15.
- The aspheric terms are printed with three decimals only, so rays far from the axis do not meet
  exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
