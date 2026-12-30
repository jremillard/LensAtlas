# Camera lens, 7 elements, 6.14 mm, f/2.09

- lens: US11808919B2/example-2
- source: US11808919B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: 2.09
- half_field_deg: 43.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.14 mm at f/2.09, with a half field of 43.45 degrees.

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
- Half field: 43.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.28849 | 0.7633 | 1.547 / 56.1 | element 1, asphere |
| 2 | 8.20854 | 0.11509 | air | asphere |
| 3 | 6.35935 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.79882 | 0.45821 | air | asphere |
| 5 | 26.99476 | 0.42935 | 1.642 / 23.9 | element 3, asphere |
| 6 | -81.29169 | 0.30492 | air | asphere |
| 7 | -64.86509 | 0.27801 | 1.68 / 19.2 | element 4, asphere |
| 8 | 19.19682 | 0.35142 | air | asphere |
| 9 | 9.71006 | 0.37424 | 1.571 / 37.4 | element 5, asphere |
| 10 | 15.43466 | 0.59445 | air | asphere |
| 11 | 3.13158 | 0.48624 | 1.547 / 56.1 | element 6, asphere |
| 12 | 10.38317 | 1.24176 | air | asphere |
| 13 | -9.93485 | 0.41013 | 1.547 / 56.1 | element 7, asphere |
| 14 | 3.17888 | 0.10286 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.83 | -2E-02 | 2.1E-01 | -9.5E-01 | 2.76E+00 | -5.39E+00 | 7.28E+00 | -6.96E+00 |
| 2 | 15.47 | -7E-02 | 5.7E-01 | -3.65E+00 | 1.504E+01 | -4.134E+01 | 7.879E+01 | -1.0679E+02 |
| 3 | 16.23 | -1E-01 | 6.5E-01 | -4.48E+00 | 2.109E+01 | -6.71E+01 | 1.489E+02 | -2.3574E+02 |
| 4 | 3.9 | -7E-02 | 6.5E-01 | -4.94E+00 | 2.479E+01 | -8.298E+01 | 1.9285E+02 | -3.1973E+02 |
| 5 | -94.97 | 0 | -1.7E-01 | 9.9E-01 | -3.83E+00 | 1.022E+01 | -1.937E+01 | 2.655E+01 |
| 6 | 99 | 2E-02 | -3E-01 | 1.42E+00 | -4.65E+00 | 1.064E+01 | -1.745E+01 | 2.082E+01 |
| 7 | 99 | 4E-02 | -4.9E-01 | 1.9E+00 | -4.94E+00 | 8.86E+00 | -1.122E+01 | 1.021E+01 |
| 8 | 94.77 | 0 | -1.5E-01 | 3.7E-01 | -6.3E-01 | 7.1E-01 | -5.4E-01 | 2.6E-01 |
| 9 | 13.99 | -5E-02 | -1E-02 | 6E-02 | -7E-02 | 6E-02 | -3E-02 | 2E-02 |
| 10 | -58.84 | -7E-02 | 1E-02 | 2E-02 | -1E-02 | 0 | 0 | 0 |
| 11 | -6.41 | 2E-02 | -3E-02 | 2E-02 | -1E-02 | 0 | 0 | 0 |
| 12 | -8.72 | 5E-02 | -3E-02 | 1E-02 | 0 | 0 | 0 | 0 |
| 13 | -2.03 | -9E-02 | 5E-02 | -2E-02 | 1E-02 | 0 | 0 | 0 |
| 14 | -17.14 | -5E-02 | 2E-02 | -1E-02 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75E+00 | -2.31E+00 | 7.8E-01 | -1.8E-01 | 3E-02 | 0 | 0 |
| 2 | 1.0435E+02 | -7.367E+01 | 3.722E+01 | -1.311E+01 | 3.06E+00 | -4.2E-01 | 3E-02 |
| 3 | 2.6941E+02 | -2.2252E+02 | 1.3148E+02 | -5.414E+01 | 1.475E+01 | -2.39E+00 | 1.7E-01 |
| 4 | 3.8355E+02 | -3.338E+02 | 2.0868E+02 | -9.131E+01 | 2.653E+01 | -4.6E+00 | 3.6E-01 |
| 5 | -2.655E+01 | 1.935E+01 | -1.014E+01 | 3.72E+00 | -9.1E-01 | 1.3E-01 | -1E-02 |
| 6 | -1.819E+01 | 1.161E+01 | -5.34E+00 | 1.72E+00 | -3.7E-01 | 5E-02 | 0 |
| 7 | -6.71E+00 | 3.17E+00 | -1.05E+00 | 2.4E-01 | -3E-02 | 0 | 0 |
| 8 | -7E-02 | 0 | 1E-02 | 0 | 0 | 0 | 0 |
| 9 | -1E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | lens table of Example 2 in text.md |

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
