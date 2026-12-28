# Camera lens with Forbes surfaces, 7 elements, 13.1 mm, f/2

- lens: US12593119B2/example-1000
- source: US12593119B2
- example: Example 1000, tables 20, 21, 1
- type: camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.1
- f_number: 2
- half_field_deg: 39.1
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 7
elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 13.1 mm
at f/2, with a half field of 39.1 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 6.55.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.095 | air | S1 in the patent, stop |
| 2 | 5.488 | 1.318 | 1.58 / 59.45 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 15.69 | 0.418 | air | S3 in the patent, Forbes Qcon |
| 4 | -27.704 | 0.33 | 1.65 / 21.78 | S4 in the patent, element 2, Forbes Qcon |
| 5 | -282.717 | 0.315 | air | S5 in the patent, Forbes Qcon |
| 6 | 9.98 | 0.376 | 1.64 / 23.37 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 8.269 | 0.43 | air | S7 in the patent, Forbes Qcon |
| 8 | 7.214 | 0.426 | 1.75 / 27.71 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 8.025 | 0.699 | air | S9 in the patent, Forbes Qcon |
| 10 | -6.935 | 0.404 | 1.64 / 23.37 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -15.627 | 0.18 | air | S11 in the patent, Forbes Qcon |
| 12 | -23.396 | 1.423 | 1.75 / 52.43 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -6.236 | 7.1 | air | S13 in the patent, Forbes Qcon |
| 14 | -15.089 | 1.424 | 1.54 / 55.99 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 15.34 | 0.238 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.61 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.435 | 5.002E-02 | 1.923E-02 | 3.655E-03 | 1.317E-04 | -3.206E-04 | -1.266E-04 | -3.507E-05 |
| 3 | 0 | 3.346 | -7.572E-02 | 1.189E-02 | -3.167E-04 | -5.946E-04 | 3.659E-04 | 2.430E-04 | -9.735E-06 |
| 4 | 0 | 3.296 | 2.744E-01 | -6.799E-02 | 2.373E-02 | -1.366E-03 | 1.986E-03 | -4.930E-05 | -1.801E-04 |
| 5 | 0 | 3.185 | 2.833E-01 | -8.883E-02 | 3.090E-02 | -2.104E-04 | 2.037E-03 | 8.652E-05 | -2.348E-05 |
| 6 | 0 | 3.107 | -2.719E-01 | 3.963E-02 | -3.736E-03 | -1.893E-03 | 1.350E-03 | 1.456E-03 | 4.098E-04 |
| 7 | 0 | 3.009 | -4.217E-01 | 6.410E-02 | -2.386E-02 | -9.752E-03 | -2.356E-03 | 3.057E-04 | 2.124E-04 |
| 8 | 0 | 2.977 | -7.884E-01 | -5.166E-02 | 6.128E-03 | -5.476E-03 | -1.609E-03 | -6.836E-05 | 2.410E-04 |
| 9 | 0 | 2.964 | -2.987E-01 | -3.838E-02 | 5.225E-03 | -2.759E-03 | 1.407E-04 | 3.219E-05 | 6.245E-05 |
| 10 | 0 | 3.051 | 4.321E-01 | -5.039E-03 | -1.595E-02 | -1.685E-03 | 8.996E-04 | -5.355E-04 | -5.956E-05 |
| 11 | 0 | 3.473 | 1.457E-01 | -6.641E-03 | -5.240E-03 | -4.904E-03 | -2.225E-03 | -1.419E-03 | 3.236E-04 |
| 12 | 0 | 4.053 | 1.869E-01 | 7.094E-02 | -2.167E-02 | -1.287E-02 | -1.924E-03 | 5.020E-04 | 9.564E-04 |
| 13 | 0 | 4.416 | 7.823E-01 | 1.748E-01 | -3.634E-02 | -3.794E-02 | -1.061E-02 | -9.185E-04 | 8.961E-05 |
| 14 | 0 | 7.963 | -1.304E+00 | 7.078E-01 | -9.398E-02 | 2.563E-02 | 0 | 0 | 0 |
| 15 | 0 | 9.619 | -6.107E+00 | 7.241E-01 | -1.507E-02 | 1.531E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 13.77 | mm | 0.11 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -46.91 | mm | 0.375 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -81.82 | mm | 0.655 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 77.39 | mm | 0.619 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -19.69 | mm | 0.158 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 10.85 | mm | 0.0868 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -13.69 | mm | 0.11 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 39.1 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 15.9 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 15.901.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length is up to 4.6% off, because the indices are printed with only two decimals. The
  axis is sharp if the image plane is moved to the best focus, by up to 0.33 mm.
- The space that collapses when the camera is off is that of the working state.
- The coefficient table prints nothing from A4 on for surfaces 14 and 15. These terms are taken as
  0, but they may be missing.
- **Doubtful values** `f_element1` (calculated 13.89), `f_element6` (calculated 10.95): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `f`: printed 13.1, calculated 13.33. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element7`: printed -13.69, calculated -13.86. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI compared the numbers with the source. They agree, but the patent leaves a question
  open, see above.
