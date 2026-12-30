# Camera lens, 7 elements, 6.08291 mm, f/1.88

- lens: US11988896B2/example-5
- source: US11988896B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08291
- f_number: 1.88
- half_field_deg: 42.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.08291 mm at f/1.88, with a half field of 42.15 degrees.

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
- Half field: 42.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.33815 | 0.974522 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 9.04954 | 0.04 | air | asphere |
| 3 | 6.73902 | 0.3 | 1.6776 / 19.25 | element 2, asphere |
| 4 | 3.83116 | 0.414899 | air | asphere |
| 5 | 26.9658 | 0.357568 | 1.5704 / 37.36 | element 3, asphere |
| 6 | 257.243 | 0.327213 | air | asphere |
| 7 | 36.3661 | 0.319 | 1.6776 / 19.25 | element 4, asphere |
| 8 | 17.2543 | 0.544789 | air | asphere |
| 9 | 11.3895 | 0.483831 | 1.5704 / 37.36 | element 5, asphere |
| 10 | 6.38177 | 0.323176 | air | asphere |
| 11 | 2.59335 | 0.729815 | 1.5361 / 55.66 | element 6, asphere |
| 12 | 20.2977 | 0.814997 | air | asphere |
| 13 | -25.5797 | 0.5 | 1.5361 / 55.66 | element 7, asphere |
| 14 | 2.80181 | 0.339027 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.521157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.898 | 1.3E-02 | -3.4E-02 | 1.74E-01 | -5.37E-01 | 1.107E+00 | -1.58E+00 | 1.6E+00 |
| 2 | 21.147 | -3E-02 | 2.5E-02 | 2.8E-02 | -1.13E-01 | 5.9E-02 | 3.52E-01 | -9.83E-01 |
| 3 | 16.981 | -2.7E-02 | -5.1E-02 | 4.19E-01 | -1.27E+00 | 2.139E+00 | -1.733E+00 | -5.09E-01 |
| 4 | 3.368 | -3.9E-02 | 3.42E-01 | -2.249E+00 | 9.731E+00 | -2.8602E+01 | 5.9102E+01 | -8.7714E+01 |
| 5 | 79.145 | -4.8E-02 | 4.28E-01 | -2.987E+00 | 1.3156E+01 | -3.9189E+01 | 8.2057E+01 | -1.23531E+02 |
| 6 | 95 | -1.4E-02 | -4.5E-02 | 3.11E-01 | -1.413E+00 | 4.194E+00 | -8.429E+00 | 1.1802E+01 |
| 7 | -17.302 | -8.5E-02 | 3.55E-01 | -1.93E+00 | 6.553E+00 | -1.495E+01 | 2.3869E+01 | -2.7351E+01 |
| 8 | 44.471 | -4.3E-02 | 0 | 1.2E-02 | -2.3E-02 | 3E-03 | 4.6E-02 | -8E-02 |
| 9 | 9.592 | -5.1E-02 | 3.8E-02 | -2.1E-02 | 8E-03 | -2E-03 | 0 | 0 |
| 10 | -69.231 | -7.7E-02 | 3.2E-02 | -8E-03 | 1E-03 | 0 | 0 | 0 |
| 11 | -5.764 | -2E-03 | -5E-03 | -3E-03 | 4E-03 | -2E-03 | 1E-03 | 0 |
| 12 | 21.077 | 4.8E-02 | -2E-02 | -2E-03 | 5E-03 | -3E-03 | 1E-03 | 0 |
| 13 | -30.344 | -7.4E-02 | 2.7E-02 | -9E-03 | 3E-03 | -1E-03 | 0 | 0 |
| 14 | -12.145 | -3.7E-02 | 8E-03 | -1E-03 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.163E+00 | 6.07E-01 |
| 2 | 1.327E+00 | -1.117E+00 |
| 3 | 3.023E+00 | -3.757E+00 |
| 4 | 9.4476E+01 | -7.3872E+01 |
| 5 | 1.35129E+02 | -1.07407E+02 |
| 6 | -1.1717E+01 | 8.296E+00 |
| 7 | 2.2785E+01 | -1.3825E+01 |
| 8 | 7.3E-02 | -4.2E-02 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08291 | mm | 0.006 | printed | text of the example, in text.md |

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
