# Miniature camera lens, 6 elements, 4.2537 mm, f/1.81

- lens: US11269161B2/table-3
- source: US11269161B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2537
- f_number: 1.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system having six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.2537 mm at f/1.81.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.81 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.55.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.667 | 0.662 | 1.546 / 56.1 | element 1, asphere |
| 2 | 5.513 | 0.086 | air | asphere |
| 3 | 6.379 | 0.219 | 1.667 / 20.4 | element 2, asphere |
| 4 | 3.190 | 0.285 | air | asphere |
| 5 | 4.420 | 0.291 | 1.546 / 56.1 | element 3, asphere |
| 6 | 5.020 | 0.35 | air | asphere |
| 7 | 3.370 | 0.25 | 1.620 / 25.8 | element 4, asphere |
| 8 | 3.135 | 0.44 | air | asphere |
| 9 | 5.646 | 0.555 | 1.546 / 56.1 | element 5, asphere |
| 10 | -2.337 | 0.51 | air | asphere |
| 11 | -2.161 | 0.34 | 1.536 / 55.7 | element 6, asphere |
| 12 | 3.600 | 0.1 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 14 | infinity | 0.701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.233 | 4.9E-02 | -1.21E-01 | 4.64E-01 | -9.88E-01 | 1.249E+00 | -9.31E-01 | 3.75E-01 | -6.3E-02 |
| 2 | -22.535 | -9.5E-02 | 1.3E-01 | -4.4E-02 | -2.67E-01 | 5.45E-01 | -5E-01 | 2.35E-01 | -4.6E-02 |
| 3 | 23.337 | -1.79E-01 | 3.11E-01 | -1.84E-01 | -4.59E-01 | 1.268E+00 | -1.389E+00 | 7.64E-01 | -1.73E-01 |
| 4 | 4.13 | -7.2E-02 | -8.9E-02 | 1.39E+00 | -4.502E+00 | 7.772E+00 | -7.675E+00 | 4.121E+00 | -9.33E-01 |
| 5 | -0.663 | -1.03E-01 | -1.61E-01 | 1.51E+00 | -5.53E+00 | 1.0594E+01 | -1.1386E+01 | 6.469E+00 | -1.5E+00 |
| 6 | -0.956 | -9.5E-02 | -1.59E-01 | 1.069E+00 | -3.009E+00 | 4.498E+00 | -3.818E+00 | 1.726E+00 | -3.19E-01 |
| 7 | -23.842 | -2.11E-01 | 2.07E-01 | -1.67E-01 | -4.4E-02 | 2.54E-01 | -2.68E-01 | 1.22E-01 | -2E-02 |
| 8 | -18.958 | -2.56E-01 | 3.63E-01 | -6.19E-01 | 7.41E-01 | -5.68E-01 | 2.62E-01 | -6.5E-02 | 7E-03 |
| 9 | -58.401 | 3.1E-02 | -6.1E-02 | 6.5E-02 | -5.6E-02 | 2.4E-02 | -5E-03 | 1E-03 | 0 |
| 10 | -1.01 | 1.09E-01 | -8.4E-02 | 8.9E-02 | -7E-02 | 2.9E-02 | -7E-03 | 1E-03 | 0 |
| 11 | -6.784 | -1.11E-01 | 2.7E-02 | 9E-03 | -5E-03 | 1E-03 | 0 | 0 | 0 |
| 12 | -3.126 | -1.2E-01 | 5.3E-02 | -1.8E-02 | 5E-03 | -1E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2537 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 2 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
