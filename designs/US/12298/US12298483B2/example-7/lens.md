# Miniature camera lens, 7 elements, 4 mm

- lens: US12298483B2/example-7
- source: US12298483B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: not given
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics from a patent on lens modules for telephones.
It has 7 elements and 14 aspheric surfaces. The focal length is 4 mm, with a half field of 40.7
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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | 2.158 | 0.415 | 1.544 / 56.1 | element 1, asphere |
| 3 | -135.165 | 0.1 | air | asphere |
| 4 | -252.549 | 0.22 | 1.635 / 24 | element 2, asphere |
| 5 | 6.167 | 0.372 | air | asphere |
| 6 | 5.119 | 0.298 | 1.544 / 56.1 | element 3, asphere |
| 7 | 4.903 | 0.165 | air | asphere |
| 8 | 7.23 | 0.313 | 1.635 / 24 | element 4, asphere |
| 9 | 7.191 | 0.238 | air | asphere |
| 10 | -4.289 | 0.634 | 1.544 / 56.1 | element 5, asphere |
| 11 | -1.256 | 0.1 | air | asphere |
| 12 | -1.725 | 0.221 | 1.635 / 24 | element 6, asphere |
| 13 | -2.419 | 0.221 | air | asphere |
| 14 | 2.586 | 0.744 | 1.544 / 56.1 | element 7, asphere |
| 15 | 1.189 | 0.527 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter |
| 17 | infinity | 0.515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.9E-02 | 1.5E-02 | -7.9E-02 | 8.9E-02 | -5E-02 | -2.3E-02 |
| 3 | 0 | -1.29E-01 | 2.24E-01 | -2.95E-01 | 2.33E-01 | -2.06E-01 | 7.3E-02 |
| 4 | 0 | -2.26E-01 | 5.11E-01 | -6.28E-01 | 4.15E-01 | -2.04E-01 | 6.2E-02 |
| 5 | -75 | -1.38E-01 | 3.03E-01 | -3.77E-01 | 1.99E-01 | -4.6E-02 | 0 |
| 6 | 0 | -1.3E-01 | 2.4E-02 | -3.7E-02 | 3E-03 | -2.3E-02 | 9E-03 |
| 7 | 0 | -1.18E-01 | 7E-03 | -8E-03 | -3.1E-02 | 1.6E-02 | -8E-03 |
| 8 | -50 | -1.5E-01 | 1.7E-02 | -2.4E-02 | 5E-03 | -1E-03 | -3E-03 |
| 9 | 25 | -1.19E-01 | 2E-03 | -8E-03 | 0 | 2E-03 | 0 |
| 10 | 7.25 | 4E-02 | -3.2E-02 | -1E-03 | 1E-03 | 2E-03 | 0 |
| 11 | -0.377 | 5.5E-02 | 1.4E-02 | -3E-03 | -1E-03 | 3E-03 | 0 |
| 12 | 0 | 4.9E-02 | -5E-03 | 1.7E-02 | -9E-03 | 2E-03 | 0 |
| 13 | 0 | 1.7E-02 | 7E-03 | 0 | 1E-03 | 0 | 0 |
| 14 | -18.411 | -7.4E-02 | 5E-03 | 4E-03 | -1E-03 | 0 | 0 |
| 15 | -4.222 | -5E-02 | 1.2E-02 | -2E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | lens table of Example 7 in text.md |
| f_e1 | focal length of element 1 |  | 3.907 | mm | 0.039 | printed | text of example 7 |
| f_e2 | focal length of element 2 |  | -9.478 | mm | 0.095 | printed | text of example 7 |
| f_e3 | focal length of element 3 |  | -415.933 | mm | 12.47799 | printed | text of example 7 |
| f_e4 | focal length of element 4 |  | 986.711 | mm | 29.60133 | printed | text of example 7 |
| f_e5 | focal length of element 5 |  | 3.042 | mm | 0.03 | printed | text of example 7 |
| f_e6 | focal length of element 6 |  | -10.825 | mm | 0.108 | printed | text of example 7 |
| f_e7 | focal length of element 7 |  | -4.979 | mm | 0.05 | printed | text of example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own (ST) in front of the first lens, so the numbers of the surfaces here
  are one higher than in the table.
- The half field is half of ANG, from ANG/f in table 15.
- The aspheric terms are printed with three decimals only, so rays far from the axis do not meet
  exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
