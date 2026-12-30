# Camera lens, 7 elements, 6.17 mm, f/2.1

- lens: US11808919B2/example-1
- source: US11808919B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 2.1
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.17 mm at f/2.1, with a half field of 43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.29841 | 0.76239 | 1.547 / 56.1 | element 1, asphere |
| 2 | 8.22112 | 0.11438 | air | asphere |
| 3 | 6.38617 | 0.21051 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.81806 | 0.46482 | air | asphere |
| 5 | 25.87199 | 0.43025 | 1.642 / 23.9 | element 3, asphere |
| 6 | -96.68416 | 0.30698 | air | asphere |
| 7 | -65.14354 | 0.2755 | 1.68 / 19.2 | element 4, asphere |
| 8 | 19.20686 | 0.34914 | air | asphere |
| 9 | 9.76229 | 0.37269 | 1.571 / 37.4 | element 5, asphere |
| 10 | 15.69514 | 0.59161 | air | asphere |
| 11 | 3.17056 | 0.46896 | 1.547 / 56.1 | element 6, asphere |
| 12 | 10.95091 | 1.26839 | air | asphere |
| 13 | -9.64588 | 0.411 | 1.547 / 56.1 | element 7, asphere |
| 14 | 3.17913 | 0.10832 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.83 | -1E-02 | 1.7E-01 | -7.8E-01 | 2.32E+00 | -4.74E+00 | 6.88E+00 | -7.21E+00 |
| 2 | 15.36 | -6E-02 | 4.3E-01 | -3.03E+00 | 1.358E+01 | -3.995E+01 | 8.055E+01 | -1.1448E+02 |
| 3 | 16.18 | -8E-02 | 3.5E-01 | -2.16E+00 | 9.86E+00 | -3.068E+01 | 6.665E+01 | -1.0341E+02 |
| 4 | 3.88 | -7E-02 | 6.2E-01 | -4.74E+00 | 2.357E+01 | -7.717E+01 | 1.7386E+02 | -2.7774E+02 |
| 5 | -95 | 0 | -1.2E-01 | 6E-01 | -1.95E+00 | 4.25E+00 | -6.35E+00 | 6.59E+00 |
| 6 | 99 | 2E-02 | -3.4E-01 | 1.83E+00 | -6.58E+00 | 1.636E+01 | -2.877E+01 | 3.64E+01 |
| 7 | 99 | 4E-02 | -4.9E-01 | 1.86E+00 | -4.69E+00 | 8.05E+00 | -9.64E+00 | 8.15E+00 |
| 8 | 93.86 | 0 | -1.5E-01 | 4.1E-01 | -7.6E-01 | 9.5E-01 | -8.3E-01 | 5.2E-01 |
| 9 | 13.88 | -5E-02 | -1E-02 | 7E-02 | -1E-01 | 9E-02 | -6E-02 | 3E-02 |
| 10 | -54.79 | -7E-02 | 1E-02 | 2E-02 | -2E-02 | 1E-02 | -1E-02 | 0 |
| 11 | -6.27 | 2E-02 | -3E-02 | 1E-02 | -1E-02 | 0 | 0 | 0 |
| 12 | -2.72 | 5E-02 | -3E-02 | 1E-02 | 0 | 0 | 0 | 0 |
| 13 | -3.31 | -8E-02 | 5E-02 | -2E-02 | 1E-02 | 0 | 0 | 0 |
| 14 | -18.4 | -5E-02 | 2E-02 | -1E-02 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 5.53E+00 | -3.09E+00 | 1.25E+00 | -3.6E-01 | 7E-02 | -1E-02 | 0 |
| 2 | 1.1648E+02 | -8.517E+01 | 4.437E+01 | -1.606E+01 | 3.84E+00 | -5.4E-01 | 3E-02 |
| 3 | 1.1599E+02 | -9.419E+01 | 5.483E+01 | -2.229E+01 | 6.01E+00 | -9.7E-01 | 7E-02 |
| 4 | 3.1976E+02 | -2.6637E+02 | 1.5917E+02 | -6.652E+01 | 1.847E+01 | -3.06E+00 | 2.3E-01 |
| 5 | -4.72E+00 | 2.26E+00 | -6.6E-01 | 8E-02 | 1E-02 | -1E-02 | 0 |
| 6 | -3.339E+01 | 2.22E+01 | -1.058E+01 | 3.51E+00 | -7.7E-01 | 1E-01 | -1E-02 |
| 7 | -4.86E+00 | 2E+00 | -5.4E-01 | 8E-02 | 0 | 0 | 0 |
| 8 | -2.3E-01 | 7E-02 | -1E-02 | 0 | 0 | 0 | 0 |
| 9 | -1E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | lens table of Example 1 in text.md |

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
