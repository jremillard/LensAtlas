# Miniature camera lens, 7 elements

- lens: US12242032B2/example-8
- source: US12242032B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 1.58
- half_field_deg: 39.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.02 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0231035 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.002076 | 0.290476 | 1.546 / 56.114 | element 1, asphere |
| 2 | 1.735025 | 0.046207 | air | asphere |
| 3 | 1.510849 | 0.69189 | 1.546 / 56.114 | element 2, asphere |
| 4 | 25.17448 | 0.050782 | air | asphere |
| 5 | 6.622812 | 0.20331 | 1.679 / 19.236 | element 3, asphere |
| 6 | 2.690882 | 0.397038 | air | asphere |
| 7 | 404.2399 | 0.304853 | 1.646 / 23.528 | element 4, asphere |
| 8 | 26.39909 | 0.238795 | air | asphere |
| 9 | 2.030671 | 0.231034 | 1.646 / 23.528 | element 5, asphere |
| 10 | 2.049104 | 0.337714 | air | asphere |
| 11 | 9.000096 | 0.577572 | 1.546 / 56.114 | element 6, asphere |
| 12 | -1.67925 | 0.339723 | air | asphere |
| 13 | -3.83664 | 0.33269 | 1.546 / 56.114 | element 7, asphere |
| 14 | 1.71 | 0.146102 | air | asphere |
| 15 | infinity | 0.11 | 1.5187 / 64.1664 |  |
| 16 | infinity | 0.603297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5658 | -1E-04 | 4.8E-03 | -3.38E-02 | 5.8E-03 | 2.58E-02 | -2.4E-02 | 8.7E-03 |
| 2 | -8.9286 | -6.17E-02 | -7.2E-03 | 1.9E-02 | 3.08E-02 | -4.58E-02 | 1.96E-02 | -2.9E-03 |
| 3 | -2.4366 | -1.18E-01 | 1.78E-01 | -2.127E-01 | 3.039E-01 | -2.613E-01 | 1.138E-01 | -1.82E-02 |
| 4 | 100 | -9.32E-02 | 2.737E-01 | -6.752E-01 | 1.2227E+00 | -1.4655E+00 | 1.1E+00 | -4.621E-01 |
| 5 | 0 | -1.401E-01 | 3.995E-01 | -8.103E-01 | 1.2941E+00 | -1.4787E+00 | 1.1095E+00 | -4.775E-01 |
| 6 | 4.6754 | -9.13E-02 | 2.084E-01 | -3.503E-01 | 3.957E-01 | -2.854E-01 | 6.7E-02 | 5.58E-02 |
| 7 | 0 | -1.191E-01 | 1.586E-01 | -5.241E-01 | 1.0591E+00 | -1.4826E+00 | 1.3333E+00 | -7.155E-01 |
| 8 | 0 | -2.012E-01 | 3.026E-01 | -6.033E-01 | 8.015E-01 | -7.547E-01 | 4.799E-01 | -1.903E-01 |
| 9 | -18.968 | -7.05E-02 | -1.7E-02 | 8.54E-02 | -9.5E-02 | 3.72E-02 | 3.1E-03 | -7E-03 |
| 10 | -15.615 | -7.61E-02 | -1.14E-02 | 7.15E-02 | -8.3E-02 | 5.09E-02 | -1.82E-02 | 3.5E-03 |
| 11 | 0 | -8.3E-03 | -3.55E-02 | 2.53E-02 | -2.45E-02 | 1.45E-02 | -4.5E-03 | 7E-04 |
| 12 | -1.1609 | 1.552E-01 | -1.513E-01 | 1.068E-01 | -5.71E-02 | 2.15E-02 | -5E-03 | 6E-04 |
| 13 | -4.7786 | -1.272E-01 | -5.5E-03 | 4.92E-02 | -2.32E-02 | 5.3E-03 | -7E-04 | 4E-05 |
| 14 | -8.9618 | -1.184E-01 | 5.65E-02 | -1.95E-02 | 4.8E-03 | -9E-04 | 1E-04 | -6E-06 |

| surface | A18 |
|---|---|
| 1 | -1.2E-03 |
| 3 | -1.2E-03 |
| 4 | 8.13E-02 |
| 5 | 8.77E-02 |
| 6 | -3.36E-02 |
| 7 | 1.765E-01 |
| 8 | 3.67E-02 |
| 9 | 1.6E-03 |
| 10 | -3E-04 |
| 11 | -5E-05 |
| 12 | -3E-05 |
| 13 | -1E-06 |
| 14 | 2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | text of the example in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.603297 | mm | 0.08 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The patent prints the aspheric terms with four or five decimals. The high ones cancel each other,
  so rays near the edge of the field do not meet well.
