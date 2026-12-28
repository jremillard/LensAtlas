# Camera lens with Forbes surfaces, 8 elements, 13.2 mm, f/2

- lens: US12593119B2/example-1500
- source: US12593119B2
- example: Example 1500, tables 35, 36, 1
- type: camera lens
- elements: 8
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.2
- f_number: 2
- half_field_deg: 39.4
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 8
elements with 16 surfaces with Forbes Qcon polynomials up to order 18. The focal length is 13.2 mm
at f/2, with a half field of 39.4 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 6.6.
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.494 | air | S1 in the patent, stop |
| 2 | 7.657 | 0.901 | 1.54 / 55.91 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 107.057 | 0.21 | air | S3 in the patent, Forbes Qcon |
| 4 | -48.306 | 0.295 | 1.67 / 19.44 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 41.959 | 0.116 | air | S5 in the patent, Forbes Qcon |
| 6 | 21.922 | 0.397 | 1.61 / 25.98 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 5.607 | 0.106 | air | S7 in the patent, Forbes Qcon |
| 8 | 5.453 | 0.904 | 1.64 / 23.51 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 55.523 | 1.139 | air | S9 in the patent, Forbes Qcon |
| 10 | -3.972 | 0.412 | 1.66 / 20.37 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -6.471 | 0.157 | air | S11 in the patent, Forbes Qcon |
| 12 | 246.542 | 1.199 | 1.54 / 55.91 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -6.345 | 0.177 | air | S13 in the patent, Forbes Qcon |
| 14 | -6.372 | 0.73 | 1.54 / 55.91 | S14 in the patent, element 7, Forbes Qcon |
| 15 | -6.265 | 8.12 | air | S15 in the patent, Forbes Qcon |
| 16 | -9.38 | 0.85 | 1.54 / 55.91 | S16 in the patent, element 8, Forbes Qcon |
| 17 | 28.902 | 0.5 | air | S17 in the patent, Forbes Qcon |
| 18 | infinity | 0.21 | 1.52 / 64.17 | S18 in the patent |
| 19 | infinity | 0.303 | air | S19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.45 | -2.469E-01 | -1.438E-02 | 1.904E-03 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 3.45 | -9.930E-02 | -2.812E-02 | 8.326E-03 | -9.317E-04 | -2.698E-04 | 0 | 0 | 0 |
| 4 | 0 | 3.55 | 9.246E-02 | -1.182E-01 | 2.438E-02 | -4.846E-03 | -2.299E-03 | 0 | 0 | 0 |
| 5 | 0 | 3.6 | 2.517E-01 | -1.189E-01 | 1.268E-02 | -8.922E-03 | -7.397E-04 | 1.759E-04 | 0 | 0 |
| 6 | 0 | 3.65 | 4.045E-01 | 5.631E-02 | -3.458E-03 | -5.764E-04 | 3.646E-03 | 1.197E-03 | 5.762E-04 | 0 |
| 7 | 0 | 3.65 | -8.877E-01 | 2.412E-01 | 1.765E-03 | 1.056E-02 | 1.439E-03 | 3.035E-03 | 1.448E-03 | 0 |
| 8 | 0 | 3.65 | -9.234E-01 | 2.566E-01 | 3.189E-02 | 1.579E-02 | 3.193E-03 | 2.294E-03 | 1.037E-03 | 0 |
| 9 | 0 | 3.65 | -2.653E-01 | 7.598E-02 | 3.497E-02 | 7.540E-03 | 2.396E-03 | 7.310E-05 | 1.092E-04 | 0 |
| 10 | 0 | 3.65 | 1.118E+00 | -2.755E-02 | 4.450E-02 | -5.308E-03 | 4.547E-03 | 7.679E-04 | 1.488E-03 | 4.45E-04 |
| 11 | 0 | 3.85 | 9.315E-01 | -1.944E-02 | 6.237E-02 | 1.738E-03 | 9.201E-03 | 8.693E-04 | 1.689E-03 | 5.03E-04 |
| 12 | 0 | 3.85 | -6.634E-01 | 5.333E-02 | 5.310E-02 | 3.425E-02 | 1.890E-02 | 5.849E-03 | 1.045E-03 | 3.347E-04 |
| 13 | 0 | 3.85 | -7.973E-03 | -5.870E-03 | -3.239E-03 | -2.326E-03 | 1.158E-03 | 1.445E-03 | -8.931E-04 | 5.032E-05 |
| 14 | 0 | 4.25 | -1.316E-02 | -1.447E-03 | 3.163E-02 | 7.507E-03 | -2.724E-03 | -5.502E-03 | -3.435E-03 | 3.098E-04 |
| 15 | 0 | 4.25 | -3.488E-01 | -1.423E-02 | 5.162E-02 | 3.651E-02 | 1.753E-02 | 6.219E-03 | 1.298E-03 | 2.331E-04 |
| 16 | 0 | 7.85 | -2.353E-01 | 7.871E-01 | -9.935E-02 | 3.144E-02 | -3.689E-03 | 6.368E-03 | -5.464E-04 | 8.309E-04 |
| 17 | 0 | 9.75 | -2.626E+00 | 5.124E-01 | -7.258E-02 | 3.113E-02 | -8.399E-03 | 6.362E-03 | -7.124E-04 | 7.999E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.2 | mm | 0.0528 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 15.04 | mm | 0.12 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -33.21 | mm | 0.266 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -12.31 | mm | 0.0985 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 9.33 | mm | 0.0746 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -16.54 | mm | 0.132 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 11.33 | mm | 0.0906 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 199.96 | mm | 1.6 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -12.85 | mm | 0.103 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 39.4 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 16.72 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 16.726.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f`: printed 13.2, calculated 13.29. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element1`: printed 15.04, calculated 15.22. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element3`: printed -12.31, calculated -12.47. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element5`: printed -16.54, calculated -16.68. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element6`: printed 11.33, calculated 11.47. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element7`: printed 199.96, calculated 203.7. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element8`: printed -12.85, calculated -13.01. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI has not compared this file yet.
