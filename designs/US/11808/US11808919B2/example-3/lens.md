# Camera lens, 7 elements, 6.14 mm, f/2.07

- lens: US11808919B2/example-3
- source: US11808919B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: 2.07
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.14 mm at f/2.07, with a half field of 43.4 degrees.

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
| 1 | 2.29153 | 0.77274 | 1.547 / 56.1 | element 1, asphere |
| 2 | 8.23456 | 0.10919 | air | asphere |
| 3 | 6.40025 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.81715 | 0.45841 | air | asphere |
| 5 | 21.37334 | 0.41688 | 1.642 / 23.9 | element 3, asphere |
| 6 | -850.29506 | 0.32297 | air | asphere |
| 7 | -71.39633 | 0.289 | 1.68 / 19.2 | element 4, asphere |
| 8 | 19.34188 | 0.3523 | air | asphere |
| 9 | 9.74308 | 0.37428 | 1.571 / 37.4 | element 5, asphere |
| 10 | 13.72711 | 0.57535 | air | asphere |
| 11 | 3.08993 | 0.49707 | 1.547 / 56.1 | element 6, asphere |
| 12 | 11.16346 | 1.23182 | air | asphere |
| 13 | -9.63838 | 0.41 | 1.547 / 56.1 | element 7, asphere |
| 14 | 3.13516 | 0.1 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.83 | -2E-02 | 1.9E-01 | -8.6E-01 | 2.44E+00 | -4.62E+00 | 6.03E+00 | -5.53E+00 |
| 2 | 15.73 | -6E-02 | 4.2E-01 | -2.64E+00 | 1.093E+01 | -3.018E+01 | 5.766E+01 | -7.821E+01 |
| 3 | 16.24 | -8E-02 | 3.7E-01 | -2.22E+00 | 9.87E+00 | -2.999E+01 | 6.375E+01 | -9.67E+01 |
| 4 | 3.84 | -6E-02 | 4.2E-01 | -2.91E+00 | 1.381E+01 | -4.357E+01 | 9.51E+01 | -1.4794E+02 |
| 5 | -95 | 0 | -1.3E-01 | 6.2E-01 | -1.83E+00 | 3.53E+00 | -4.4E+00 | 3.22E+00 |
| 6 | 99 | 2E-02 | -3.5E-01 | 1.75E+00 | -5.9E+00 | 1.371E+01 | -2.259E+01 | 2.684E+01 |
| 7 | 99 | 5E-02 | -5.7E-01 | 2.39E+00 | -6.73E+00 | 1.305E+01 | -1.795E+01 | 1.785E+01 |
| 8 | 95.22 | 0 | -1.4E-01 | 3.8E-01 | -7E-01 | 9E-01 | -8.2E-01 | 5.3E-01 |
| 9 | 13.62 | -5E-02 | 0 | 4E-02 | -6E-02 | 5E-02 | -3E-02 | 2E-02 |
| 10 | -69.03 | -8E-02 | 2E-02 | 0 | 0 | 0 | 0 | 0 |
| 11 | -6.3 | 2E-02 | -2E-02 | 1E-02 | 0 | 0 | 0 | 0 |
| 12 | -1.63 | 4E-02 | -2E-02 | 0 | 0 | 0 | 0 | 0 |
| 13 | -1.29 | -1E-01 | 7E-02 | -3E-02 | 1E-02 | 0 | 0 | 0 |
| 14 | -19.37 | -6E-02 | 3E-02 | -1E-02 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.58E+00 | -1.62E+00 | 5E-01 | -1E-01 | 1E-02 | 0 | 0 |
| 2 | 7.637E+01 | -5.383E+01 | 2.712E+01 | -9.52E+00 | 2.21E+00 | -3.1E-01 | 2E-02 |
| 3 | 1.0577E+02 | -8.348E+01 | 4.703E+01 | -1.842E+01 | 4.76E+00 | -7.3E-01 | 5E-02 |
| 4 | 1.6668E+02 | -1.3656E+02 | 8.065E+01 | -3.348E+01 | 9.27E+00 | -1.54E+00 | 1.2E-01 |
| 5 | -7.1E-01 | -1.11E+00 | 1.35E+00 | -7.5E-01 | 2.4E-01 | -4E-02 | 0 |
| 6 | -2.32E+01 | 1.457E+01 | -6.57E+00 | 2.07E+00 | -4.3E-01 | 5E-02 | 0 |
| 7 | -1.295E+01 | 6.85E+00 | -2.6E+00 | 6.9E-01 | -1.2E-01 | 1E-02 | 0 |
| 8 | -2.5E-01 | 8E-02 | -2E-02 | 0 | 0 | 0 | 0 |
| 9 | -1E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | lens table of Example 3 in text.md |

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
