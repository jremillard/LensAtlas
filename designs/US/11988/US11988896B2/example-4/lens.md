# Camera lens, 7 elements, 6.11088 mm, f/1.88

- lens: US11988896B2/example-4
- source: US11988896B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.11088
- f_number: 1.88
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.11088 mm at f/1.88, with a half field of 42 degrees.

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
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.31998 | 0.967215 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 9.1314 | 0.0696496 | air | asphere |
| 3 | 6.81342 | 0.3 | 1.6776 / 19.25 | element 2, asphere |
| 4 | 3.80661 | 0.350527 | air | asphere |
| 5 | 61.427 | 0.393632 | 1.6187 / 25.95 | element 3, asphere |
| 6 | -42.9241 | 0.298373 | air | asphere |
| 7 | 45.9659 | 0.3 | 1.6776 / 19.25 | element 4, asphere |
| 8 | 18.8282 | 0.616003 | air | asphere |
| 9 | 12.2025 | 0.449959 | 1.5704 / 37.36 | element 5, asphere |
| 10 | 6.04715 | 0.324875 | air | asphere |
| 11 | 2.6353 | 0.777272 | 1.5459 / 56.11 | element 6, asphere |
| 12 | 22.4437 | 0.752502 | air | asphere |
| 13 | -25.4299 | 0.5 | 1.5361 / 55.66 | element 7, asphere |
| 14 | 2.80931 | 0.339027 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.550965 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.868 | 3.5E-02 | -1.91E-01 | 7.93E-01 | -2.061E+00 | 3.612E+00 | -4.449E+00 | 3.944E+00 |
| 2 | 21.06 | -5E-03 | -1.95E-01 | 1.056E+00 | -3.215E+00 | 6.47E+00 | -9.065E+00 | 9.071E+00 |
| 3 | 17.042 | -2.9E-02 | -6.1E-02 | 4.14E-01 | -1.194E+00 | 2.246E+00 | -2.997E+00 | 2.967E+00 |
| 4 | 3.395 | -2.7E-02 | 1.8E-01 | -1.398E+00 | 7.159E+00 | -2.397E+01 | 5.5132E+01 | -8.9942E+01 |
| 5 | -94.609 | -3.2E-02 | 3.56E-01 | -3.301E+00 | 1.81E+01 | -6.4583E+01 | 1.57989E+02 | -2.7303E+02 |
| 6 | -37.791 | 1E-03 | -1.83E-01 | 9.08E-01 | -2.878E+00 | 6.108E+00 | -8.931E+00 | 9.054E+00 |
| 7 | 88.203 | -9.6E-02 | 3.72E-01 | -1.951E+00 | 6.419E+00 | -1.4255E+01 | 2.2265E+01 | -2.5088E+01 |
| 8 | 91.88 | -5.1E-02 | 3.1E-02 | -1.1E-01 | 2.62E-01 | -4.26E-01 | 4.88E-01 | -4.01E-01 |
| 9 | 12.735 | -4.6E-02 | 2.9E-02 | -9E-03 | -2E-03 | 3E-03 | -1E-03 | 0 |
| 10 | -90.69 | -5.5E-02 | -4E-03 | 3.8E-02 | -3.9E-02 | 2.4E-02 | -1E-02 | 3E-03 |
| 11 | -6.353 | -3E-03 | -1E-02 | 6E-03 | -2E-03 | 1E-03 | 0 | 0 |
| 12 | 19.379 | 3.6E-02 | -2E-02 | 4E-03 | 1E-03 | -1E-03 | 0 | 0 |
| 13 | -6.859 | -8.8E-02 | 3.2E-02 | -8E-03 | 2E-03 | -1E-03 | 0 | 0 |
| 14 | -13.357 | -4.2E-02 | 9E-03 | 0 | -1E-03 | 0 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.546E+00 | 1.197E+00 |
| 2 | -6.562E+00 | 3.434E+00 |
| 3 | -2.253E+00 | 1.338E+00 |
| 4 | 1.05829E+02 | -9.0164E+01 |
| 5 | 3.38436E+02 | -3.01875E+02 |
| 6 | -6.259E+00 | 2.774E+00 |
| 7 | 2.0664E+01 | -1.2467E+01 |
| 8 | 2.39E-01 | -1.03E-01 |
| 9 | 0 | 0 |
| 10 | -1E-03 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.11088 | mm | 0.006 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.644 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Aspheric terms too coarse:** the patent prints them with three decimals only, up to A20. They
  describe the surfaces near the axis, up to about 0.6 mm. Farther out the rounding errors are
  larger than the aspheric shape, so the lens cannot be calculated at its printed F-number.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
