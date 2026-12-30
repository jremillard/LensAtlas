# Camera lens, 7 elements, 6.21249 mm, f/1.88

- lens: US11988896B2/example-2
- source: US11988896B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.21249
- f_number: 1.88
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 6.21249 mm at f/1.88, with a half field of 41.5 degrees.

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
| 1 | 2.29427 | 1.023 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 9.38213 | 0.0628204 | air | asphere |
| 3 | 6.86138 | 0.26 | 1.6776 / 19.25 | element 2, asphere |
| 4 | 3.86409 | 0.385873 | air | asphere |
| 5 | 36.4843 | 0.388203 | 1.6187 / 25.95 | element 3, asphere |
| 6 | -754.986 | 0.299696 | air | asphere |
| 7 | 28.8125 | 0.280109 | 1.6776 / 19.25 | element 4, asphere |
| 8 | 14.8574 | 0.686178 | air | asphere |
| 9 | 10.1998 | 0.396608 | 1.5704 / 37.36 | element 5, asphere |
| 10 | 7.24956 | 0.420097 | air | asphere |
| 11 | 2.85191 | 0.672962 | 1.5459 / 56.11 | element 6, asphere |
| 12 | 13.7016 | 0.708767 | air | asphere |
| 13 | -11.9845 | 0.603752 | 1.5459 / 56.11 | element 7, asphere |
| 14 | 3.3455 | 0.339027 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.462911 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.925 | -1.7E-02 | 1.69E-01 | -6.03E-01 | 1.381E+00 | -2.137E+00 | 2.321E+00 | -1.811E+00 |
| 2 | 21.109 | -3.9E-02 | 8.1E-02 | -2.23E-01 | 5.7E-01 | -1.069E+00 | 1.42E+00 | -1.354E+00 |
| 3 | 16.894 | -4.9E-02 | 8.3E-02 | -2.29E-01 | 7.35E-01 | -1.752E+00 | 2.904E+00 | -3.406E+00 |
| 4 | 3.315 | -1.7E-02 | 1.8E-02 | -5E-02 | 3.65E-01 | -1.343E+00 | 3.02E+00 | -4.619E+00 |
| 5 | -95 | 2.1E-02 | -4.22E-01 | 3.041E+00 | -1.3574E+01 | 4.0349E+01 | -8.3357E+01 | 1.2281E+02 |
| 6 | 95 | -1.6E-02 | -3.9E-02 | 2.47E-01 | -8.6E-01 | 1.903E+00 | -2.801E+00 | 2.74E+00 |
| 7 | 57.741 | -2.6E-02 | -3.4E-01 | 1.956E+00 | -6.857E+00 | 1.6065E+01 | -2.6358E+01 | 3.1048E+01 |
| 8 | 53.224 | -6E-02 | 5.9E-02 | -2.08E-01 | 5.87E-01 | -1.16E+00 | 1.596E+00 | -1.556E+00 |
| 9 | 7.908 | -7.6E-02 | 6.4E-02 | -7.7E-02 | 1.1E-01 | -1.36E-01 | 1.21E-01 | -7.7E-02 |
| 10 | -95 | -9.2E-02 | 5.7E-02 | -5.8E-02 | 7.2E-02 | -7.3E-02 | 5.4E-02 | -2.8E-02 |
| 11 | -7.008 | 6E-03 | -2.1E-02 | 1.6E-02 | -9E-03 | 4E-03 | -1E-03 | 0 |
| 12 | -8.997 | 4.3E-02 | -3.2E-02 | 1.3E-02 | -2E-03 | 0 | 0 | 0 |
| 13 | -8.9 | -4.1E-02 | -8E-03 | 1.3E-02 | -5E-03 | 1E-03 | 0 | 0 |
| 14 | -19.481 | -3E-03 | -2.2E-02 | 1.4E-02 | -5E-03 | 1E-03 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.026E+00 | -4.23E-01 |
| 2 | 9.37E-01 | -4.72E-01 |
| 3 | 2.874E+00 | -1.755E+00 |
| 4 | 5.025E+00 | -3.94E+00 |
| 5 | -1.30759E+02 | 1.00828E+02 |
| 6 | -1.699E+00 | 5.43E-01 |
| 7 | -2.6561E+01 | 1.6511E+01 |
| 8 | 1.091E+00 | -5.52E-01 |
| 9 | 3.5E-02 | -1.1E-02 |
| 10 | 1.1E-02 | -3E-03 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.21249 | mm | 0.006 | printed | text of the example, in text.md |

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
