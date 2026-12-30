# Miniature camera lens, 6 elements, 5.2 mm

- lens: US10908389B2/example-1
- source: US10908389B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Telescopic optical
imaging system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.422 | 0.725 | 1.544 / 56 | element 1, asphere |
| 2 | 5.626 | 0.05 | air | asphere |
| 3 | 5.168 | 0.23 | 1.65 / 21.5 | element 2, asphere |
| 4 | 2.363 | 0.185 | air | asphere |
| 5 | 1.93 | 0.234 | 1.544 / 56 | element 3, asphere |
| 6 | 2.219 | 0.985 | air | asphere |
| 7 | -5.182 | 0.35 | 1.65 / 21.5 | element 4, asphere |
| 8 | -3.717 | 0.22 | air | asphere |
| 9 | -2.019 | 0.563 | 1.65 / 21.5 | element 5, asphere |
| 10 | -3.01 | 0.1 | air | asphere |
| 11 | 8.045 | 0.45 | 1.516 / 55.65 | element 6, asphere |
| 12 | 2.923 | 0.046 | air | asphere |
| 13 | infinity | 0.21 | 1.519 / 64.2 |  |
| 14 | infinity | 0.751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.187 | 8E-03 | -7E-03 | 2.3E-02 | -2.9E-02 | 9E-03 | 7E-03 | -6E-03 |
| 2 | -12.289 | -1.73E-01 | 4.91E-01 | -9.17E-01 | 1.13E+00 | -8.58E-01 | 3.54E-01 | -6.2E-02 |
| 3 | 4.423 | -2.42E-01 | 7.92E-01 | -1.392E+00 | 1.612E+00 | -1.054E+00 | 3.12E-01 | -1.8E-02 |
| 4 | 4.708 | -2.28E-01 | 7.06E-01 | -1.389E+00 | 2.204E+00 | -2.412E+00 | 1.746E+00 | -5.97E-01 |
| 5 | -11.724 | -7.1E-02 | -3.9E-02 | 1.97E-01 | -4.64E-01 | 7.44E-01 | -5.43E-01 | 1.39E-01 |
| 6 | -22.915 | 1.01E-01 | -5.26E-01 | 1.197E+00 | -2.056E+00 | 2.361E+00 | -1.533E+00 | 4.03E-01 |
| 7 | 22.543 | -6.6E-02 | -2.04E-01 | 3.32E-01 | -4.95E-01 | 3.74E-01 | -1.32E-01 | 0 |
| 8 | -23.337 | -4.8E-02 | -1.29E-01 | 2.36E-01 | -2.23E-01 | 1.32E-01 | -4.2E-02 | 5E-03 |
| 9 | -13.49 | -1.01E-01 | 7.7E-02 | 2E-03 | -3E-02 | 1.7E-02 | -4E-03 | 0 |
| 10 | -12.622 | -1.62E-01 | 1.51E-01 | -9E-02 | 2.8E-02 | -4E-03 | 0 | 0 |
| 11 | 12.405 | -3.78E-01 | 3.04E-01 | -1.56E-01 | 4.9E-02 | -9E-03 | 1E-03 | 0 |
| 12 | 0.223 | -2.52E-01 | 1.51E-01 | -7.5E-02 | 3E-02 | -6E-03 | 1E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 12 were missing or had been read wrongly.
