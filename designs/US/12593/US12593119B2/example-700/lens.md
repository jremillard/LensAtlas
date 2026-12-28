# Camera lens with Forbes surfaces, 7 elements, 13.4 mm, f/2

- lens: US12593119B2/example-700
- source: US12593119B2
- example: Example 700, tables 11, 12, 1
- type: camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.4
- f_number: 2
- half_field_deg: 38.6
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 7
elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 13.4 mm
at f/2, with a half field of 38.6 degrees. It is a phone camera that pops out: when it is off, the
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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | S1 in the patent, stop |
| 2 | 8.118 | 0.57 | 1.55 / 56.02 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 13.007 | 0.15 | air | S3 in the patent, Forbes Qcon |
| 4 | 13.861 | 0.33 | 1.67 / 19.44 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 15.876 | 0.182 | air | S5 in the patent, Forbes Qcon |
| 6 | 25.961 | 0.33 | 1.58 / 28.22 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 5.248 | 0.157 | air | S7 in the patent, Forbes Qcon |
| 8 | 5.778 | 1.071 | 1.88 / 40.78 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 37.193 | 1.637 | air | S9 in the patent, Forbes Qcon |
| 10 | -3.556 | 0.712 | 1.63 / 23.36 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -5.742 | 0.15 | air | S11 in the patent, Forbes Qcon |
| 12 | 1654.871 | 1.052 | 1.55 / 56.02 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -7.788 | 8.01 | air | S13 in the patent, Forbes Qcon |
| 14 | -33.826 | 1.386 | 1.53 / 56.16 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 16.297 | 0.256 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.61 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.39 | -3.730E-01 | -1.514E-02 | 2.945E-03 | -4.989E-04 | -4.893E-04 | 3.602E-05 | 9.729E-05 |
| 3 | 0 | 3.388 | -2.961E-01 | -3.935E-02 | 4.904E-03 | 2.612E-05 | -1.171E-03 | 9.917E-04 | -3.303E-05 |
| 4 | 0 | 3.376 | -2.066E-01 | -8.890E-02 | 1.620E-02 | 3.787E-03 | -2.122E-03 | 1.619E-03 | -3.584E-04 |
| 5 | 0 | 3.405 | 6.021E-02 | -1.244E-01 | 3.506E-02 | 4.437E-03 | -4.114E-03 | 1.635E-03 | -4.492E-04 |
| 6 | 0 | 3.438 | 4.547E-01 | -6.225E-02 | 2.113E-02 | 5.558E-04 | -2.004E-03 | 8.672E-04 | -1.981E-04 |
| 7 | 0 | 3.385 | -5.643E-01 | 5.145E-03 | -1.265E-02 | -1.390E-03 | 8.441E-04 | 8.169E-04 | -3.232E-04 |
| 8 | 0 | 3.304 | -1.129E-01 | 4.829E-02 | 2.524E-03 | 7.171E-04 | -2.463E-04 | 2.781E-04 | -3.720E-05 |
| 9 | 0 | 3.154 | 1.262E-01 | 3.003E-02 | 6.768E-03 | 1.160E-03 | -3.417E-05 | -2.070E-06 | 1.232E-05 |
| 10 | 0 | 3.098 | 6.435E-01 | 2.731E-02 | 1.313E-02 | 1.166E-03 | 6.432E-04 | 1.006E-04 | 7.294E-05 |
| 11 | 0 | 3.489 | 4.682E-01 | 1.917E-02 | 2.533E-04 | -4.889E-04 | -4.309E-04 | 3.393E-05 | -3.081E-05 |
| 12 | 0 | 3.647 | -5.625E-01 | -3.789E-03 | -1.003E-02 | 3.206E-03 | 2.586E-04 | 4.192E-04 | -1.253E-05 |
| 13 | 0 | 3.876 | -2.461E-01 | -1.794E-02 | 7.369E-03 | 6.491E-03 | 3.107E-03 | 9.339E-04 | 2.311E-04 |
| 14 | 0 | 7.963 | -2.665E+00 | 5.812E-01 | -4.696E-02 | 3.626E-02 | -4.361E-03 | -1.111E-03 | -1.748E-03 |
| 15 | 0 | 9.619 | -5.889E+00 | 5.626E-01 | 1.325E-02 | 1.334E-01 | 1.995E-04 | 2.381E-03 | -2.411E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4 | mm | 0.0536 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 37.83 | mm | 0.303 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 151.7 | mm | 1.21 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -11.25 | mm | 0.09 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 7.59 | mm | 0.0607 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -16.78 | mm | 0.134 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 14.14 | mm | 0.113 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -20.36 | mm | 0.163 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 38.6 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 16.82 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 16.813.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f`: printed 13.4, calculated 13.26. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element2`: printed 151.7, calculated 152.9. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element3`: printed -11.25, calculated -11.41. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element4`: printed 7.59, calculated 7.651. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element5`: printed -16.78, calculated -16.96. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element7`: printed -20.36, calculated -20.55. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI has not compared this file yet.
