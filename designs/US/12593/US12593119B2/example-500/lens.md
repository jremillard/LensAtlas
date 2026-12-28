# Miniature camera lens with Forbes surfaces, 7 elements, 9.15 mm, f/2

- lens: US12593119B2/example-500
- source: US12593119B2
- example: Example 500, tables 5, 6, 1
- type: miniature camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.15
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It
has 7 elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is
9.15 mm at f/2, with a half field of 38 degrees. It is a phone camera that pops out: when it is off,
the space before the last lens group or the image collapses. The table here is the working state.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Indices and Abbe numbers are printed with two decimals. The patent says that its focal lengths are
  for 555 nm.
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 4.575.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | S1 in the patent, stop |
| 2 | 4.701 | 0.599 | 1.55 / 56.02 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 8.623 | 0.093 | air | S3 in the patent, Forbes Qcon |
| 4 | 10.955 | 0.33 | 1.67 / 19.44 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 8.676 | 0.115 | air | S5 in the patent, Forbes Qcon |
| 6 | 11.464 | 0.33 | 1.59 / 28.3 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 3.421 | 0.091 | air | S7 in the patent, Forbes Qcon |
| 8 | 3.71 | 0.77 | 1.88 / 40.78 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 19.987 | 1.166 | air | S9 in the patent, Forbes Qcon |
| 10 | -2.38 | 0.466 | 1.66 / 20.37 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -3.364 | 0.089 | air | S11 in the patent, Forbes Qcon |
| 12 | -39.543 | 0.658 | 1.55 / 56.02 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -5.606 | 4.78 | air | S13 in the patent, Forbes Qcon |
| 14 | -8.385 | 0.712 | 1.53 / 56.16 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 49.689 | 0.058 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.11 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.71 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.312 | -2.228E-01 | -2.048E-02 | -7.882E-05 | -1.050E-05 | -9.895E-06 | 3.323E-05 | 6.008E-06 |
| 3 | 0 | 2.31 | -1.717E-01 | -4.906E-02 | 9.485E-03 | -1.358E-03 | 8.433E-04 | -4.676E-04 | 1.264E-04 |
| 4 | 0 | 2.302 | -8.608E-02 | -7.006E-02 | 1.927E-02 | -2.466E-03 | 1.023E-03 | -4.285E-04 | 6.084E-05 |
| 5 | 0 | 2.322 | 2.442E-02 | -9.880E-02 | 2.945E-02 | -2.683E-03 | -5.068E-04 | 7.937E-05 | -7.299E-05 |
| 6 | 0 | 2.344 | 3.409E-01 | -2.368E-02 | 1.068E-02 | -1.336E-03 | -8.614E-04 | 2.075E-04 | -3.049E-04 |
| 7 | 0 | 2.308 | -3.385E-01 | 5.580E-02 | -2.051E-02 | -4.065E-03 | -6.339E-04 | -5.556E-05 | -4.174E-04 |
| 8 | 0 | 2.253 | -1.273E-01 | 2.876E-02 | -1.878E-03 | -4.929E-04 | -3.378E-04 | -7.682E-05 | -7.572E-05 |
| 9 | 0 | 2.15 | 1.016E-01 | 5.743E-03 | 1.365E-03 | 2.982E-04 | -1.878E-04 | -1.123E-04 | -3.653E-05 |
| 10 | 0 | 2.112 | 4.558E-01 | 2.672E-02 | 8.358E-03 | 7.761E-04 | 4.735E-04 | -2.554E-05 | 5.436E-05 |
| 11 | 0 | 2.379 | 3.537E-01 | 2.741E-02 | -6.241E-04 | -3.601E-04 | -5.909E-04 | -1.719E-04 | 2.542E-05 |
| 12 | 0 | 2.487 | -4.523E-01 | 8.071E-03 | -5.215E-03 | 1.521E-03 | -1.550E-03 | -4.599E-04 | -2.452E-04 |
| 13 | 0 | 2.642 | -2.108E-01 | 8.015E-03 | 9.941E-03 | 3.511E-03 | 2.021E-04 | -2.512E-04 | -1.698E-04 |
| 14 | 0 | 5.429 | -7.379E-01 | 4.538E-01 | -1.127E-02 | 1.093E-02 | -6.463E-03 | -1.341E-03 | 4.945E-04 |
| 15 | 0 | 6.558 | -2.956E+00 | 7.554E-01 | 2.869E-01 | 1.268E-01 | 2.273E-02 | 3.099E-03 | 7.579E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.15 | mm | 0.0366 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 17.87 | mm | 0.143 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -65.6 | mm | 0.525 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -8.38 | mm | 0.067 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 5.02 | mm | 0.0402 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -15.07 | mm | 0.121 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 11.83 | mm | 0.0946 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -13.35 | mm | 0.107 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 38 deg | 7.15 | mm | 0.143 | printed | tables and text next to them |

## Printed but not compared

- Total length 11.07 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 11.077.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f_element4`: printed 5.02, calculated 5.065. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element7`: printed -13.35, calculated -13.48. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI has not compared this file yet.
