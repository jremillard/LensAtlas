# Camera lens with Forbes surfaces, 6 elements, 12.2 mm, f/2.5

- lens: US12593119B2/example-900
- source: US12593119B2
- example: Example 900, tables 17, 18, 1
- type: camera lens
- elements: 6
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.2
- f_number: 2.5
- half_field_deg: 41.1
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 6
elements with 12 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 12.2 mm
at f/2.5, with a half field of 41.1 degrees. It is a phone camera that pops out: when it is off, the
space before the last lens group or the image collapses. The table here is the working state.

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
- Entrance pupil diameter: 4.88.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.83 | air | S1 in the patent, stop |
| 2 | 3.851 | 1.041 | 1.54 / 55.91 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 10.916 | 0.348 | air | S3 in the patent, Forbes Qcon |
| 4 | 5.19 | 0.318 | 1.67 / 19.44 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 3.978 | 1.151 | air | S5 in the patent, Forbes Qcon |
| 6 | -33.307 | 0.453 | 1.54 / 55.91 | S6 in the patent, element 3, Forbes Qcon |
| 7 | -15.915 | 0.737 | air | S7 in the patent, Forbes Qcon |
| 8 | -3.797 | 0.871 | 1.67 / 19.44 | S8 in the patent, element 4, Forbes Qcon |
| 9 | -5.467 | 0.226 | air | S9 in the patent, Forbes Qcon |
| 10 | 7.497 | 1.206 | 1.54 / 55.91 | S10 in the patent, element 5, Forbes Qcon |
| 11 | 37.557 | 5 | air | S11 in the patent, Forbes Qcon |
| 12 | -49.973 | 1.169 | 1.54 / 55.91 | S12 in the patent, element 6, Forbes Qcon |
| 13 | 9.459 | 0.337 | air | S13 in the patent, Forbes Qcon |
| 14 | infinity | 0.21 | 1.52 / 64.17 | S14 in the patent |
| 15 | infinity | 0.61 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.491 | 4.440E-02 | 9.801E-03 | 2.525E-03 | 5.460E-04 | 9.609E-05 | -8.114E-06 | 0 |
| 3 | 0 | 2.458 | -3.707E-02 | 1.324E-02 | -1.374E-03 | 1.848E-05 | -1.084E-04 | -8.918E-06 | 0 |
| 4 | 0 | 2.421 | -1.545E-01 | 2.164E-02 | -9.674E-03 | -7.402E-04 | -2.033E-05 | 2.019E-05 | 0 |
| 5 | 0 | 2.342 | -1.074E-02 | 3.903E-02 | -1.296E-03 | 4.145E-04 | 1.481E-04 | -6.227E-05 | 0 |
| 6 | 0 | 2.393 | -2.229E-01 | 2.616E-02 | 1.354E-02 | 2.289E-03 | 2.499E-04 | -1.424E-04 | 0 |
| 7 | 0 | 2.537 | -2.120E-01 | 3.323E-02 | 1.339E-02 | 2.864E-04 | -1.163E-04 | -1.725E-04 | -4.524E-05 |
| 8 | 0 | 3.094 | 9.095E-01 | 3.023E-02 | 2.507E-03 | -5.696E-03 | 3.022E-03 | -4.446E-04 | -1.182E-04 |
| 9 | 0 | 3.592 | 5.490E-01 | 1.013E-01 | -3.267E-02 | -4.194E-03 | 2.606E-03 | -4.025E-04 | -1.797E-04 |
| 10 | 0 | 4.01 | -1.866E+00 | 1.988E-01 | -1.808E-02 | 1.183E-02 | -1.467E-03 | -5.540E-04 | -5.377E-04 |
| 11 | 0 | 4.321 | -1.429E+00 | -1.897E-02 | -5.209E-03 | -8.930E-04 | 4.458E-03 | 7.204E-04 | 6.093E-04 |
| 12 | 0 | 7.594 | -3.232E+00 | 1.078E+00 | -1.596E-01 | 1.507E-02 | -1.296E-02 | 7.023E-03 | -1.074E-03 |
| 13 | 0 | 8.882 | -9.125E+00 | 9.677E-01 | -1.603E-01 | 3.356E-02 | -5.957E-02 | 1.294E-02 | -2.078E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 10.35 | mm | 0.0828 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -28.23 | mm | 0.226 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 55.24 | mm | 0.442 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -23.29 | mm | 0.186 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 16.89 | mm | 0.135 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -14.45 | mm | 0.116 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.1 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 13.8 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 13.677.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f`: printed 12.2, calculated 12.65. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element1`: printed 10.35, calculated 10.48. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element3`: printed 55.24, calculated 55.93. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element5`: printed 16.89, calculated 17.11. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element6`: printed -14.45, calculated -14.63. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI has not compared this file yet.
