# Miniature camera lens, 7 elements, 4.522 mm

- lens: US12298483B2/example-5
- source: US12298483B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.522
- f_number: not given
- half_field_deg: 36.77
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics from a patent on lens modules for telephones.
It has 7 elements and 14 aspheric surfaces. The focal length is 4.522 mm, with a half field of 36.77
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
- Half field: 36.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | 2.004 | 0.44 | 1.544 / 56.1 | element 1, asphere |
| 3 | 9.413 | 0.102 | air | asphere |
| 4 | 5.035 | 0.22 | 1.635 / 24 | element 2, asphere |
| 5 | 2.52 | 0.305 | air | asphere |
| 6 | 4.272 | 0.481 | 1.544 / 56.1 | element 3, asphere |
| 7 | -18.245 | 0.322 | air | asphere |
| 8 | -2.964 | 0.262 | 1.635 / 24 | element 4, asphere |
| 9 | -2.883 | 0.125 | air | asphere |
| 10 | -2.348 | 0.329 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.975 | 0.15 | air | asphere |
| 12 | 5.085 | 0.581 | 1.635 / 24 | element 6, asphere |
| 13 | 2.965 | 0.516 | air | asphere |
| 14 | 2.794 | 0.5 | 1.544 / 56.1 | element 7, asphere |
| 15 | 1.494 | 0.317 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter |
| 17 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.6E-02 | 7E-03 | -6.3E-02 | 7.3E-02 | -6.3E-02 | 1.2E-02 |
| 3 | 0 | -1.41E-01 | 2.45E-01 | -3.69E-01 | 2.86E-01 | -1.25E-01 | 1.8E-02 |
| 4 | 0 | -2.55E-01 | 5.26E-01 | -6.43E-01 | 4.74E-01 | -1.71E-01 | 2.1E-02 |
| 5 | -10.034 | -1.2E-01 | 3.24E-01 | -3.54E-01 | 2.2E-01 | -4.9E-02 | 0 |
| 6 | 0 | -1.03E-01 | 6E-03 | -2.8E-02 | 2.2E-02 | -2E-02 | 1.5E-02 |
| 7 | 0 | -6.8E-02 | -2.6E-02 | 1.1E-02 | -1.8E-02 | 2.3E-02 | -9E-03 |
| 8 | -2.42 | -2.1E-02 | 3.2E-02 | -1.6E-02 | 1.1E-02 | 1E-03 | -1E-03 |
| 9 | -0.992 | -1.8E-02 | 2.9E-02 | -1.1E-02 | -1E-03 | 2E-03 | 0 |
| 10 | 0.398 | 6.7E-02 | 7E-03 | -2E-03 | 1E-03 | -1E-03 | 0 |
| 11 | -0.449 | 4.1E-02 | 2.4E-02 | 5E-03 | -5E-03 | 0 | 0 |
| 12 | 0 | -1.03E-01 | 4E-03 | 1.6E-02 | -1.1E-02 | 2E-03 | 0 |
| 13 | 0 | -1.18E-01 | 2.8E-02 | -3E-03 | 0 | 0 | 0 |
| 14 | -21.513 | -1.41E-01 | 2.5E-02 | 4E-03 | -1E-03 | 0 | 0 |
| 15 | -6.544 | -8.7E-02 | 2.6E-02 | -5E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.522 | mm | 0.0181 | printed | lens table of Example 5 in text.md |
| f_e1 | focal length of element 1 |  | 4.584 | mm | 0.046 | printed | text of example 5 |
| f_e2 | focal length of element 2 |  | -8.221 | mm | 0.082 | printed | text of example 5 |
| f_e3 | focal length of element 3 |  | 6.41 | mm | 0.064 | printed | text of example 5 |
| f_e4 | focal length of element 4 |  | 73.896 | mm | 0.739 | printed | text of example 5 |
| f_e5 | focal length of element 5 |  | 17.417 | mm | 0.174 | printed | text of example 5 |
| f_e6 | focal length of element 6 |  | -12.539 | mm | 0.125 | printed | text of example 5 |
| f_e7 | focal length of element 7 |  | -6.829 | mm | 0.068 | printed | text of example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own (ST) in front of the first lens, so the numbers of the surfaces here
  are one higher than in the table.
- The half field is half of ANG, from ANG/f in table 15.
- The aspheric terms are printed with three decimals only, so rays far from the axis do not meet
  exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
