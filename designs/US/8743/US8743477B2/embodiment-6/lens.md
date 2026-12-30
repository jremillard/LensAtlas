# Miniature camera lens, 6 elements, 2.78 mm, f/2.2

- lens: US8743477B2/embodiment-6
- source: US8743477B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: 2.2
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.78 mm at f/2.2, with a
half field of 43.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.048 | air | stop |
| 2 | 2.189 | 0.221 | 1.634 / 23.8 | element 1, asphere |
| 3 | 1.602 | 0.109 | air | asphere |
| 4 | 1.305 | 0.35 | 1.53 / 55.8 | element 2, asphere |
| 5 | 1.963 | 0.114 | air | asphere |
| 6 | 1.899 | 0.503 | 1.535 / 56.3 | element 3, asphere |
| 7 | -7.639 | 0.308 | air | asphere |
| 8 | -0.833 | 0.24 | 1.608 / 25.7 | element 4, asphere |
| 9 | -1.973 | 0.04 | air | asphere |
| 10 | 9.467 | 0.628 | 1.53 / 55.8 | element 5, asphere |
| 11 | -1.125 | 0.035 | air | asphere |
| 12 | 1.77 | 0.562 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.828 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -15.861 | -4.1019E-02 | 1.3503E-01 | -1.3108E-01 | -1.5676E+00 | 3.7166E+00 | -2.7522E+00 |
| 3 | 0.39355 | -5.3406E-01 | 8.2411E-01 | -1.2546E+00 | 8.0106E-02 | 6.6949E-01 | -3.4243E-01 |
| 4 | -4.1753 | -2.6421E-01 | 8.3431E-01 | -1.2564E+00 | -7.4542E-01 | 3.689E+00 | -3.3569E+00 |
| 5 | -11.038 | -2.4745E-01 | 3.33E-01 | -4.5103E-01 | 3.103E-01 | -2.7082E-01 | 4.4876E-02 |
| 6 | -6.2262 | -1.613E-01 | -3.5151E-02 | -5.7648E-02 | -8.6354E-02 | 2.0927E-01 | -5.0723E-02 |
| 7 | -30 | 2.3409E-02 | -2.2079E-01 | -1.4521E-02 | -1.3994E-02 | 7.6719E-02 | 6.6261E-03 |
| 8 | -1.2357 | 4.5328E-01 | -7.9096E-01 | 1.0881E+00 | -1.0045E+00 | 5.8078E-01 | -1.4339E-01 |
| 9 | -0.92516 | 1.5717E-01 | -2.2311E-01 | 3.4617E-01 | -2.5576E-01 | 1.01E-01 | -1.7529E-02 |
| 10 | -2.2956 | -1.5807E-01 | 1.8951E-01 | -1.1092E-01 | 1.5829E-02 | 7.7109E-03 | -2.3828E-03 |
| 11 | -3.8372 | -3.814E-02 | -2.4188E-03 | 1.0919E-01 | -8.566E-02 | 2.5494E-02 | -2.7538E-03 |
| 12 | -7.8885 | -1.1008E-01 | 3.3376E-02 | -6.4316E-03 | 8.9833E-04 | 1.251E-04 | -6.1996E-05 |
| 13 | -3.8464 | -7.8848E-02 | 2.7735E-02 | -7.4213E-03 | 1.0635E-03 | -5.0105E-05 | -2.3416E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0111 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
