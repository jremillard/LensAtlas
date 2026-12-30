# Camera lens, 7 elements, 6.09 mm

- lens: US11808919B2/example-4
- source: US11808919B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.09
- f_number: not given
- half_field_deg: 43.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.09 mm, with a half field of 43.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/2 for drawings.
- Half field: 43.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.30304 | 0.76509 | 1.547 / 56.1 | element 1, asphere |
| 2 | 8.42496 | 0.0993 | air | asphere |
| 3 | 6.28862 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.83778 | 0.46488 | air | asphere |
| 5 | 25.14324 | 0.39999 | 1.642 / 23.9 | element 3, asphere |
| 6 | -272.7098 | 0.34005 | air | asphere |
| 7 | -82.16734 | 0.27969 | 1.68 / 19.2 | element 4, asphere |
| 8 | 18.94624 | 0.37621 | air | asphere |
| 9 | 9.98619 | 0.37957 | 1.571 / 37.4 | element 5, asphere |
| 10 | 12.1927 | 0.56739 | air | asphere |
| 11 | 2.96631 | 0.56695 | 1.547 / 56.1 | element 6, asphere |
| 12 | 12.41193 | 1.15413 | air | asphere |
| 13 | -10.2752 | 0.41 | 1.547 / 56.1 | element 7, asphere |
| 14 | 2.94704 | 0.10675 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.86 | 0 | 9E-02 | -3.1E-01 | 5.5E-01 | -2.4E-01 | -1.09E+00 | 2.81E+00 |
| 2 | 15.41 | -7E-02 | 4.6E-01 | -2.77E+00 | 1.087E+01 | -2.835E+01 | 5.1E+01 | -6.5E+01 |
| 3 | 16.23 | -9E-02 | 5.6E-01 | -3.8E+00 | 1.801E+01 | -5.775E+01 | 1.2896E+02 | -2.0495E+02 |
| 4 | 3.99 | -4E-02 | 2.4E-01 | -1.59E+00 | 7.3E+00 | -2.168E+01 | 4.319E+01 | -5.913E+01 |
| 5 | -95 | 0 | -1E-01 | 3.9E-01 | -9.4E-01 | 1.19E+00 | -1.1E-01 | -2.31E+00 |
| 6 | 99 | 1E-02 | -2.6E-01 | 1.29E+00 | -4.36E+00 | 1.015E+01 | -1.67E+01 | 1.976E+01 |
| 7 | 99 | 4E-02 | -5.4E-01 | 2.33E+00 | -6.72E+00 | 1.323E+01 | -1.837E+01 | 1.832E+01 |
| 8 | 92.99 | -1E-02 | -1.5E-01 | 4.9E-01 | -1.03E+00 | 1.51E+00 | -1.57E+00 | 1.19E+00 |
| 9 | 14.34 | -6E-02 | 1E-02 | 3E-02 | -6E-02 | 4E-02 | -2E-02 | 1E-02 |
| 10 | -88.58 | -9E-02 | 3E-02 | 1E-02 | -2E-02 | 2E-02 | -1E-02 | 0 |
| 11 | -6.39 | 1E-02 | -1E-02 | 0 | 0 | 0 | 0 | 0 |
| 12 | -2.06 | 4E-02 | 0 | -1E-02 | 1E-02 | 0 | 0 | 0 |
| 13 | -0.83 | -1.1E-01 | 8E-02 | -4E-02 | 1E-02 | 0 | 0 | 0 |
| 14 | -21.99 | -5E-02 | 3E-02 | -1E-02 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -3.52E+00 | 2.77E+00 | -1.46E+00 | 5.1E-01 | -1.2E-01 | 2E-02 | 0 |
| 2 | 5.954E+01 | -3.931E+01 | 1.854E+01 | -6.09E+00 | 1.32E+00 | -1.7E-01 | 1E-02 |
| 3 | 2.3446E+02 | -1.9335E+02 | 1.1376E+02 | -4.653E+01 | 1.256E+01 | -2.01E+00 | 1.4E-01 |
| 4 | 5.603E+01 | -3.629E+01 | 1.538E+01 | -3.79E+00 | 3.3E-01 | 6E-02 | -1E-02 |
| 5 | 4.36E+00 | -4.41E+00 | 2.84E+00 | -1.2E+00 | 3.2E-01 | -5E-02 | 0 |
| 6 | -1.697E+01 | 1.055E+01 | -4.7E+00 | 1.45E+00 | -3E-01 | 4E-02 | 0 |
| 7 | -1.324E+01 | 6.92E+00 | -2.58E+00 | 6.6E-01 | -1.1E-01 | 1E-02 | 0 |
| 8 | -6.6E-01 | 2.7E-01 | -8E-02 | 2E-02 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.09 | mm | 0.0244 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Half of the picture diagonal: 6 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the F-number is misprinted. The patent prints 7.91, which is the focal length of the
  first two lenses. The other examples have 2.06 to 2.1.
- **Aspheric terms too coarse:** the patent prints them with two decimals only, up to A30. They
  describe the surfaces near the axis, up to about 0.6 mm. Farther out the rounding errors are
  larger than the aspheric shape, so the lens cannot be calculated at its printed F-number.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
