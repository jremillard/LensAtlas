# Camera lens, 7 elements, 6.01 mm, f/2.06

- lens: US11808919B2/example-5
- source: US11808919B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: 2.06
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.01 mm at f/2.06, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3405 | 0.74555 | 1.547 / 56.1 | element 1, asphere |
| 2 | 8.72464 | 0.10851 | air | asphere |
| 3 | 6.7378 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.04021 | 0.46098 | air | asphere |
| 5 | 18.53728 | 0.38427 | 1.642 / 23.9 | element 3, asphere |
| 6 | 343.7002 | 0.34399 | air | asphere |
| 7 | -57.20565 | 0.27 | 1.68 / 19.2 | element 4, asphere |
| 8 | 18.7289 | 0.38351 | air | asphere |
| 9 | 10.177 | 0.41037 | 1.571 / 37.4 | element 5, asphere |
| 10 | 9.26311 | 0.53719 | air | asphere |
| 11 | 2.77358 | 0.67928 | 1.547 / 56.1 | element 6, asphere |
| 12 | 13.64237 | 1.09911 | air | asphere |
| 13 | -10.91942 | 0.41 | 1.547 / 56.1 | element 7, asphere |
| 14 | 3.12607 | 0.12724 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9 | -2E-02 | 2E-01 | -8.6E-01 | 2.46E+00 | -4.7E+00 | 6.16E+00 | -5.52E+00 |
| 2 | 17.11 | -2E-02 | 1E-02 | -3.6E-01 | 2.59E+00 | -9.42E+00 | 2.162E+01 | -3.377E+01 |
| 3 | 16.33 | -4E-02 | -1E-01 | 1.12E+00 | -5.83E+00 | 2.021E+01 | -4.843E+01 | 8.217E+01 |
| 4 | 3.48 | -4E-02 | 1.7E-01 | -1.05E+00 | 4.16E+00 | -9.55E+00 | 1.174E+01 | -3.12E+00 |
| 5 | -94.71 | 1E-02 | -1.5E-01 | 7.2E-01 | -2.3E+00 | 5.03E+00 | -7.65E+00 | 8.23E+00 |
| 6 | 99 | -2E-02 | 4E-02 | -1.6E-01 | 8E-02 | 1.09E+00 | -4.09E+00 | 7.66E+00 |
| 7 | 99 | 2E-02 | -3.7E-01 | 1.69E+00 | -5.1E+00 | 1.034E+01 | -1.455E+01 | 1.454E+01 |
| 8 | 91.17 | -3E-02 | -1E-02 | 2E-02 | -5E-02 | 9E-02 | -9E-02 | 5E-02 |
| 9 | 13.47 | -8E-02 | 6E-02 | -3E-02 | -2E-02 | 6E-02 | -5E-02 | 3E-02 |
| 10 | -95.64 | -1E-01 | 8E-02 | -6E-02 | 4E-02 | -2E-02 | 1E-02 | 0 |
| 11 | -6.89 | 1E-02 | -1E-02 | 0 | 0 | 0 | 0 | 0 |
| 12 | -5 | 4E-02 | -2E-02 | 0 | 0 | 0 | 0 | 0 |
| 13 | -0.96 | -6E-02 | 2E-02 | -1E-02 | 0 | 0 | 0 | 0 |
| 14 | -20.11 | -2E-02 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.31E+00 | -1.23E+00 | 2E-01 | 4E-02 | -3E-02 | 1E-02 | 0 |
| 2 | 3.711E+01 | -2.902E+01 | 1.607E+01 | -6.15E+00 | 1.55E+00 | -2.3E-01 | 2E-02 |
| 3 | -1.0008E+02 | 8.776E+01 | -5.49E+01 | 2.39E+01 | -6.87E+00 | 1.17E+00 | -9E-02 |
| 4 | -1.38E+01 | 2.513E+01 | -2.253E+01 | 1.226E+01 | -4.11E+00 | 7.8E-01 | -7E-02 |
| 5 | -6.31E+00 | 3.43E+00 | -1.3E+00 | 3.3E-01 | -5E-02 | 0 | 0 |
| 6 | -9.07E+00 | 7.23E+00 | -3.95E+00 | 1.46E+00 | -3.5E-01 | 5E-02 | 0 |
| 7 | -1.042E+01 | 5.34E+00 | -1.93E+00 | 4.7E-01 | -7E-02 | 1E-02 | 0 |
| 8 | -1E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Half of the picture diagonal: 6 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Aspheric terms too coarse:** the patent prints them with two decimals only, up to A30. They
  describe the surfaces near the axis, up to about 0.6 mm. Farther out the rounding errors are
  larger than the aspheric shape, so the lens cannot be calculated at its printed F-number.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
