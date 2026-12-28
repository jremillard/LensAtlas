# Camera lens with Forbes surfaces, 7 elements, 13.4 mm, f/2

- lens: US12593119B2/example-600
- source: US12593119B2
- example: Example 600, tables 8, 9, 1
- type: camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.4
- f_number: 2
- half_field_deg: 38.7
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 7
elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 13.4 mm
at f/2, with a half field of 38.7 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 6.7.
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.058 | air | S1 in the patent, stop |
| 2 | 5.277 | 0.933 | 1.58 / 59.45 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 7.679 | 0.457 | air | S3 in the patent, Forbes Qcon |
| 4 | -19.149 | 0.329 | 1.8 / 28.39 | S4 in the patent, element 2, Forbes Qcon |
| 5 | -22.862 | 0.149 | air | S5 in the patent, Forbes Qcon |
| 6 | 11.011 | 0.523 | 1.65 / 58.52 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 21.954 | 0.149 | air | S7 in the patent, Forbes Qcon |
| 8 | 5.875 | 0.412 | 1.75 / 27.71 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 4.675 | 1.292 | air | S9 in the patent, Forbes Qcon |
| 10 | -7.251 | 0.399 | 1.67 / 19.44 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -11.536 | 0.149 | air | S11 in the patent, Forbes Qcon |
| 12 | -16.526 | 1.152 | 1.75 / 52.43 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -5.945 | 7.98 | air | S13 in the patent, Forbes Qcon |
| 14 | 131.123 | 1.496 | 1.5 / 56.41 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 10.598 | 0.551 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.61 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.435 | -8.330E-02 | -1.460E-02 | -1.340E-03 | 6.450E-04 | 6.734E-05 | 1.684E-05 | 1.215E-05 |
| 3 | 0 | 3.346 | -2.180E-01 | -8.720E-03 | 4.973E-03 | 3.093E-03 | -7.664E-04 | -2.648E-05 | 1.238E-04 |
| 4 | 0 | 3.296 | 6.016E-01 | -3.329E-02 | 6.221E-03 | 3.051E-03 | -2.713E-04 | 5.560E-04 | -1.247E-04 |
| 5 | 0 | 3.185 | 5.671E-01 | -3.032E-02 | 3.896E-03 | 2.892E-03 | 1.264E-03 | 9.987E-04 | -1.156E-04 |
| 6 | 0 | 3.107 | -1.547E-01 | 2.423E-03 | 6.657E-03 | 1.069E-03 | 1.115E-03 | 2.658E-04 | -1.238E-04 |
| 7 | 0 | 3.009 | -6.753E-02 | -1.839E-02 | 1.766E-03 | -1.370E-03 | 2.450E-04 | -3.497E-05 | -8.649E-05 |
| 8 | 0 | 2.977 | -6.020E-01 | -3.387E-02 | -4.751E-03 | -5.961E-05 | 1.049E-04 | 2.363E-04 | -3.592E-06 |
| 9 | 0 | 2.964 | -5.604E-01 | 9.384E-03 | 4.645E-04 | 1.054E-03 | -2.871E-04 | 9.801E-05 | -6.196E-06 |
| 10 | 0 | 3.051 | 3.974E-02 | 3.237E-02 | 6.908E-03 | -2.147E-04 | -1.235E-03 | 3.796E-05 | 1.015E-04 |
| 11 | 0 | 3.473 | -5.742E-02 | 1.715E-02 | 2.850E-04 | -4.169E-03 | -3.032E-03 | 1.568E-03 | 2.758E-04 |
| 12 | 0 | 4.053 | -2.565E-01 | -1.954E-02 | -1.276E-02 | -3.579E-03 | 4.638E-03 | 6.031E-03 | 8.180E-04 |
| 13 | 0 | 4.416 | 5.790E-02 | 9.910E-02 | 2.532E-02 | -8.018E-03 | -9.655E-03 | -2.828E-03 | -2.185E-04 |
| 14 | 0 | 7.963 | -3.528E+00 | 7.011E-01 | -8.371E-02 | 3.460E-02 | 5.576E-04 | -3.777E-03 | -1.705E-04 |
| 15 | 0 | 9.619 | -8.035E+00 | 3.629E-01 | -6.957E-02 | 1.066E-01 | 7.556E-03 | -1.287E-02 | -4.342E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4 | mm | 0.0536 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 25.23 | mm | 0.202 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -153.41 | mm | 1.23 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 33.17 | mm | 0.265 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -35.61 | mm | 0.285 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -30.04 | mm | 0.24 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 11.72 | mm | 0.0938 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -23.02 | mm | 0.184 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 38.7 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 16.79 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 16.791.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f`: printed 13.4, calculated 13.58. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element1`: printed 25.23, calculated 25.46. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element6`: printed 11.72, calculated 11.83. The indices are printed with two
  decimals, which is enough to explain it.
- A second AI has not compared this file yet.
