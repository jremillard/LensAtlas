# Camera lens, 7 elements, 5.74564 mm, f/1.75

- lens: US11988896B2/example-1
- source: US11988896B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.74564
- f_number: 1.75
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 5.74564 mm at f/1.75, with a half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.28041 | 0.938587 | 1.5462 / 55.96 | element 1, asphere |
| 2 | 9.25794 | 0.0462435 | air | asphere |
| 3 | 6.71524 | 0.273305 | 1.6769 / 19.24 | element 2, asphere |
| 4 | 3.91701 | 0.463051 | air | asphere |
| 5 | -36.8655 | 0.365451 | 1.5704 / 37.36 | element 3, asphere |
| 6 | -15.2053 | 0.208521 | air | asphere |
| 7 | 274.567 | 0.29276 | 1.6769 / 19.24 | element 4, asphere |
| 8 | 20.2197 | 0.532776 | air | asphere |
| 9 | 13.5185 | 0.431686 | 1.5704 / 37.36 | element 5, asphere |
| 10 | 9.49223 | 0.394963 | air | asphere |
| 11 | 2.79911 | 0.803752 | 1.5366 / 55.69 | element 6, asphere |
| 12 | 22.2452 | 0.648331 | air | asphere |
| 13 | 10.4071 | 0.5 | 1.5366 / 55.69 | element 7, asphere |
| 14 | 1.96429 | 0.321401 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.5697843 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.959 | -3.9E-02 | 3.64E-01 | -1.522E+00 | 4.057E+00 | -7.31E+00 | 9.258E+00 | -8.434E+00 |
| 2 | 22.248 | -8.2E-02 | 5.07E-01 | -2.38E+00 | 7.396E+00 | -1.5603E+01 | 2.3116E+01 | -2.4609E+01 |
| 3 | 17.232 | -3.3E-02 | -5.7E-02 | 7.29E-01 | -3.322E+00 | 9.246E+00 | -1.7242E+01 | 2.2439E+01 |
| 4 | 3.145 | -3.4E-02 | 1.97E-01 | -7.82E-01 | 1.037E+00 | 4.324E+00 | -2.4782E+01 | 6.0923E+01 |
| 5 | 95 | 1.5E-02 | -4.3E-01 | 3.241E+00 | -1.5137E+01 | 4.6576E+01 | -9.8781E+01 | 1.48494E+02 |
| 6 | 90.861 | -1.6E-02 | -1.07E-01 | 7.49E-01 | -3.2E+00 | 8.912E+00 | -1.7115E+01 | 2.3412E+01 |
| 7 | -95 | -7.6E-02 | 1.57E-01 | -9.48E-01 | 3.759E+00 | -1.0162E+01 | 1.9152E+01 | -2.5672E+01 |
| 8 | 93.313 | -5E-02 | -3.2E-02 | 2.07E-01 | -5.97E-01 | 1.049E+00 | -1.233E+00 | 1.006E+00 |
| 9 | 6.992 | -8E-02 | 8.9E-02 | -1.12E-01 | 1.33E-01 | -1.23E-01 | 8.3E-02 | -4.1E-02 |
| 10 | -94.848 | -1.17E-01 | 8.4E-02 | -6.8E-02 | 5.5E-02 | -3.5E-02 | 1.6E-02 | -6E-03 |
| 11 | -5.318 | -1.6E-02 | 9E-03 | -1.2E-02 | 8E-03 | -3E-03 | 1E-03 | 0 |
| 12 | 23.563 | 3.7E-02 | -5E-03 | -1.1E-02 | 9E-03 | -4E-03 | 1E-03 | 0 |
| 13 | -95 | -1.13E-01 | 5.8E-02 | -2.4E-02 | 8E-03 | -2E-03 | 0 | 0 |
| 14 | -7.361 | -5.7E-02 | 2.3E-02 | -8E-03 | 2E-03 | 0 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 5.593E+00 | -2.701E+00 |
| 2 | 1.9044E+01 | -1.0724E+01 |
| 3 | -2.0805E+01 | 1.3831E+01 |
| 4 | -9.2199E+01 | 9.3358E+01 |
| 5 | -1.60566E+02 | 1.25266E+02 |
| 6 | -2.3182E+01 | 1.6667E+01 |
| 7 | 2.4758E+01 | -1.7209E+01 |
| 8 | -5.76E-01 | 2.3E-01 |
| 9 | 1.5E-02 | -4E-03 |
| 10 | 1E-03 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74564 | mm | 0.006 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.272 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Aspheric terms too coarse:** the patent prints them with three decimals only, up to A20. They
  describe the surfaces near the axis, up to about 0.6 mm. Farther out the rounding errors are
  larger than the aspheric shape, so the lens cannot be calculated at its printed F-number.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
