# Camera lens with Forbes surfaces, 7 elements, 12.1 mm, f/2

- lens: US12593119B2/example-800
- source: US12593119B2
- example: Example 800, tables 14, 15, 1
- type: camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.1
- f_number: 2
- half_field_deg: 41.3
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 7
elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 12.1 mm
at f/2, with a half field of 41.3 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 6.05.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.071 | air | S1 in the patent, stop |
| 2 | -9.406 | 0.343 | 1.66 / 21.26 | S2 in the patent, element 1, Forbes Qcon |
| 3 | -7.942 | 0.148 | air | S3 in the patent, Forbes Qcon |
| 4 | 6.216 | 1.07 | 1.54 / 56.05 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 21.745 | 0.149 | air | S5 in the patent, Forbes Qcon |
| 6 | 5.072 | 0.33 | 1.65 / 21.78 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 3.846 | 1.12 | air | S7 in the patent, Forbes Qcon |
| 8 | 19.026 | 0.853 | 1.54 / 56.05 | S8 in the patent, element 4, Forbes Qcon |
| 9 | -120.768 | 0.564 | air | S9 in the patent, Forbes Qcon |
| 10 | -3.422 | 0.623 | 1.62 / 24.44 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -5.257 | 0.15 | air | S11 in the patent, Forbes Qcon |
| 12 | 10.603 | 0.922 | 1.54 / 55.9 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -19.495 | 6.18 | air | S13 in the patent, Forbes Qcon |
| 14 | -23.148 | 1.396 | 1.54 / 55.99 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 10.681 | 0.319 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.61 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.313 | 8.957E-01 | 4.109E-02 | 8.360E-03 | 2.264E-03 | 5.970E-04 | -7.580E-05 | 4.376E-05 |
| 3 | 0 | 3.212 | 1.028E+00 | 7.698E-02 | 2.576E-02 | 8.420E-03 | 2.804E-03 | 5.578E-04 | 1.736E-04 |
| 4 | 0 | 3.305 | -3.018E-01 | -3.778E-02 | -5.269E-03 | -3.905E-04 | -1.633E-03 | -7.214E-04 | -1.205E-04 |
| 5 | 0 | 3.208 | -4.006E-01 | -3.108E-04 | -9.269E-03 | 8.447E-05 | -2.128E-03 | -5.100E-05 | -1.513E-04 |
| 6 | 0 | 3.16 | -2.459E-01 | 4.353E-02 | -9.540E-04 | -5.431E-04 | -2.053E-03 | 2.628E-04 | 7.901E-05 |
| 7 | 0 | 3.196 | -4.877E-01 | 1.567E-02 | -6.572E-03 | -3.724E-03 | -2.817E-03 | -2.357E-04 | 8.681E-05 |
| 8 | 0 | 3.259 | -1.187E-01 | 6.735E-02 | 3.056E-02 | 8.447E-03 | 2.631E-04 | -7.949E-04 | -3.010E-04 |
| 9 | 0 | 3.34 | -3.000E-01 | 5.534E-02 | 4.719E-02 | 1.855E-02 | 6.479E-03 | 2.460E-03 | 2.437E-04 |
| 10 | 0 | 3.39 | 1.911E+00 | 8.570E-02 | 7.185E-02 | 1.062E-02 | 1.028E-02 | 2.963E-03 | 4.296E-04 |
| 11 | 0 | 3.401 | 8.313E-01 | 2.304E-02 | 8.364E-03 | -5.818E-03 | -5.594E-05 | 3.334E-04 | -2.177E-04 |
| 12 | 0 | 3.739 | -1.184E+00 | 1.073E-01 | 2.210E-02 | 8.046E-03 | -8.268E-03 | -2.892E-03 | -1.411E-03 |
| 13 | 0 | 3.896 | -4.957E-01 | 1.422E-02 | 2.538E-02 | 4.112E-03 | -3.740E-03 | -1.547E-03 | -6.049E-04 |
| 14 | 0 | 7.839 | -2.401E+00 | 1.038E+00 | -1.558E-01 | 2.461E-02 | -1.499E-02 | 5.715E-03 | -8.238E-04 |
| 15 | 0 | 9.455 | -8.848E+00 | 1.028E+00 | 2.281E-02 | 1.962E-01 | -3.926E-02 | 2.242E-02 | -5.473E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.1 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 70.53 | mm | 0.564 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 15.54 | mm | 0.124 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -27.18 | mm | 0.217 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 30.13 | mm | 0.241 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -18.03 | mm | 0.144 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 12.72 | mm | 0.102 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -13.18 | mm | 0.105 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.3 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 14.99 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 14.987.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length is up to 4.6% off, because the indices are printed with only two decimals. The
  axis is sharp if the image plane is moved to the best focus, by up to 0.33 mm.
- The space that collapses when the camera is off is that of the working state.
- **Doubtful value** `f_element6` (calculated 12.86): the focal lengths of this patent do not belong
  to the d line, although the table gives indices without naming another line. With the indices at
  0.555 µm, estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `f`: printed 12.1, calculated 12.47. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element2`: printed 15.54, calculated 15.74. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element4`: printed 30.13, calculated 30.5. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element7`: printed -13.18, calculated -13.34. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI compared the numbers with the source and found no mistake.
