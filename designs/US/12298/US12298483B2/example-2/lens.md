# Miniature camera lens, 7 elements, 4.462 mm

- lens: US12298483B2/example-2
- source: US12298483B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.462
- f_number: not given
- half_field_deg: 34.04
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics from a patent on lens modules for telephones.
It has 7 elements and 14 aspheric surfaces. The focal length is 4.462 mm, with a half field of 34.04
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
- Half field: 34.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | 1.823 | 0.592 | 1.544 / 56.1 | element 1, asphere |
| 3 | 15.421 | 0.1 | air | asphere |
| 4 | 4.172 | 0.22 | 1.635 / 24 | element 2, asphere |
| 5 | 2.244 | 0.375 | air | asphere |
| 6 | 7.162 | 0.467 | 1.544 / 56.1 | element 3, asphere |
| 7 | -5.106 | 0.336 | air | asphere |
| 8 | -1.312 | 0.24 | 1.635 / 24 | element 4, asphere |
| 9 | -1.872 | 0.158 | air | asphere |
| 10 | -1.566 | 0.242 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.607 | 0.1 | air | asphere |
| 12 | 2.899 | 0.497 | 1.635 / 24 | element 6, asphere |
| 13 | 2.731 | 0.29 | air | asphere |
| 14 | 3.143 | 0.724 | 1.544 / 56.1 | element 7, asphere |
| 15 | 1.967 | 0.265 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter |
| 17 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1E-02 | 7E-03 | -6.2E-02 | 7.9E-02 | -6.6E-02 | 1.4E-02 |
| 3 | 0 | -1.27E-01 | 2.4E-01 | -3.7E-01 | 2.82E-01 | -1.16E-01 | 1.7E-02 |
| 4 | 0 | -2.56E-01 | 5.25E-01 | -6.4E-01 | 4.77E-01 | -1.7E-01 | 2.1E-02 |
| 5 | -7.071 | -1.24E-01 | 3.29E-01 | -3.47E-01 | 2.21E-01 | -4.3E-02 | 0 |
| 6 | 0 | -9.9E-02 | 7E-03 | -2.4E-02 | 2.1E-02 | -2E-02 | 2.1E-02 |
| 7 | 0 | -8.1E-02 | -1.1E-02 | 1.3E-02 | -1.9E-02 | 2.4E-02 | -9E-03 |
| 8 | -1.313 | -3.1E-02 | 2.5E-02 | -1.8E-02 | 1.1E-02 | -1E-03 | -1E-03 |
| 9 | -0.514 | -3E-02 | 2.7E-02 | -1E-02 | -2E-03 | 3E-03 | 1E-03 |
| 10 | 0.046 | 4.9E-02 | 8E-03 | 0 | 2E-03 | 2E-03 | 0 |
| 11 | -0.462 | 3.9E-02 | 1.5E-02 | 2E-03 | -4E-03 | 1E-03 | 0 |
| 12 | 0 | -7.6E-02 | -1.2E-02 | 1.4E-02 | -1E-02 | 2E-03 | 0 |
| 13 | 0 | -1.01E-01 | 1.5E-02 | -4E-03 | 0 | 0 | 0 |
| 14 | -22.646 | -1.35E-01 | 2.4E-02 | 7E-03 | -3E-03 | 0 | 0 |
| 15 | -8.489 | -8.1E-02 | 2.3E-02 | -4E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.462 | mm | 0.0178 | printed | lens table of Example 2 in text.md |
| f_e1 | focal length of element 1 |  | 3.742 | mm | 0.037 | printed | text of example 2 |
| f_e2 | focal length of element 2 |  | -7.998 | mm | 0.08 | printed | text of example 2 |
| f_e3 | focal length of element 3 |  | 5.553 | mm | 0.056 | printed | text of example 2 |
| f_e4 | focal length of element 4 |  | -8.276 | mm | 0.083 | printed | text of example 2 |
| f_e5 | focal length of element 5 |  | 104.962 | mm | 1.05 | printed | text of example 2 |
| f_e6 | focal length of element 6 |  | 517.567 | mm | 15.52701 | printed | text of example 2 |
| f_e7 | focal length of element 7 |  | -12.343 | mm | 0.123 | printed | text of example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own (ST) in front of the first lens, so the numbers of the surfaces here
  are one higher than in the table.
- The half field is half of ANG, from ANG/f in table 15.
- The aspheric terms are printed with three decimals only, so rays far from the axis do not meet
  exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
