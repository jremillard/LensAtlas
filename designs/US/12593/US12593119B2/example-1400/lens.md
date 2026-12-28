# Camera lens with Forbes surfaces, 8 elements, 12.7 mm, f/2

- lens: US12593119B2/example-1400
- source: US12593119B2
- example: Example 1400, tables 32, 33, 1
- type: camera lens
- elements: 8
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.7
- f_number: 2
- half_field_deg: 39.8
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 8
elements with 16 surfaces with Forbes Qcon polynomials up to order 18. The focal length is 12.7 mm
at f/2, with a half field of 39.8 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 6.35.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.173 | air | S1 in the patent, stop |
| 2 | 4.257 | 0.849 | 1.55 / 55.64 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 4.905 | 0.239 | air | S3 in the patent, Forbes Qcon |
| 4 | 5.858 | 0.767 | 1.54 / 56.02 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 21.545 | 0.155 | air | S5 in the patent, Forbes Qcon |
| 6 | 43.094 | 0.327 | 1.67 / 19.44 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 11.138 | 1.043 | air | S7 in the patent, Forbes Qcon |
| 8 | 12.884 | 0.343 | 1.66 / 20.37 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 11.853 | 0.399 | air | S9 in the patent, Forbes Qcon |
| 10 | -7.412 | 0.58 | 1.48 / 53.18 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -22.945 | 0.143 | air | S11 in the patent, Forbes Qcon |
| 12 | 23.742 | 0.887 | 1.54 / 55.93 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -7.101 | 6.07 | air | S13 in the patent, Forbes Qcon |
| 14 | -17.344 | 0.958 | 1.54 / 55.84 | S14 in the patent, element 7, Forbes Qcon |
| 15 | -13.428 | 0.144 | air | S15 in the patent, Forbes Qcon |
| 16 | -13.701 | 0.526 | 1.64 / 22.48 | S16 in the patent, element 8, Forbes Qcon |
| 17 | 15.049 | 0.418 | air | S17 in the patent, Forbes Qcon |
| 18 | infinity | 0.21 | 1.52 / 64.17 | S18 in the patent |
| 19 | infinity | 0.61 | air | S19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.143 | -1.098E-01 | -2.995E-02 | -9.778E-03 | -2.383E-03 | -3.582E-04 | -5.203E-05 | 2.764E-05 | 0 |
| 3 | 0 | 3.065 | -3.197E-01 | -3.252E-02 | -4.966E-03 | -1.075E-04 | 4.497E-04 | -2.254E-04 | 4.933E-05 | 0 |
| 4 | 0 | 3.028 | -2.078E-01 | -5.212E-03 | -1.565E-03 | -1.263E-03 | 1.891E-04 | -5.820E-04 | 1.191E-05 | 0 |
| 5 | 0 | 2.943 | -5.199E-03 | -5.229E-03 | -2.287E-03 | -1.050E-03 | -5.243E-04 | -6.759E-04 | 2.412E-04 | 0 |
| 6 | 0 | 2.842 | 2.122E-01 | 1.208E-03 | 3.425E-03 | 7.139E-04 | -6.093E-04 | -3.465E-04 | 1.582E-04 | 0 |
| 7 | 0 | 2.641 | 2.189E-01 | 1.861E-02 | 5.213E-03 | 1.194E-03 | -1.226E-04 | -7.590E-05 | 2.154E-05 | 0 |
| 8 | 0 | 2.69 | -6.105E-01 | 1.330E-02 | 6.598E-03 | -3.544E-04 | -2.222E-04 | -1.919E-04 | -6.507E-05 | 0 |
| 9 | 0 | 2.84 | -6.878E-01 | 2.026E-02 | 9.721E-03 | -7.749E-04 | -2.815E-04 | -4.442E-04 | -1.443E-04 | 0 |
| 10 | 0 | 2.974 | 7.904E-02 | -5.296E-03 | 9.013E-04 | 1.902E-03 | 5.612E-04 | -5.409E-04 | -1.665E-04 | 0 |
| 11 | 0 | 3.236 | -5.517E-01 | 2.281E-02 | -3.339E-02 | 6.714E-03 | 1.104E-03 | 2.116E-04 | -8.451E-05 | 0 |
| 12 | 0 | 3.377 | -9.074E-01 | -4.722E-03 | -1.976E-02 | 8.406E-03 | 1.459E-03 | 1.062E-03 | 1.328E-04 | 2.473E-08 |
| 13 | 0 | 3.646 | -2.077E-01 | -3.542E-02 | 1.401E-02 | 5.964E-03 | 1.823E-03 | 6.058E-05 | -1.096E-04 | -8.042E-05 |
| 14 | 0 | 7.352 | -1.488E+00 | 7.850E-01 | -1.083E-01 | 1.104E-03 | -5.708E-03 | 3.784E-03 | -9.286E-04 | 5.045E-05 |
| 15 | 0 | 8.543 | 2.265E+00 | -4.326E-01 | 3.402E-01 | -8.181E-02 | -8.215E-04 | 3.556E-03 | -2.557E-03 | 6.527E-04 |
| 16 | 0 | 9.177 | 3.244E+00 | -5.744E-01 | 2.497E-01 | -1.108E-01 | 2.505E-02 | -2.317E-03 | -3.436E-03 | -3.352E-05 |
| 17 | 0 | 9.95 | -4.293E+00 | 8.805E-01 | -2.453E-01 | 1.766E-02 | -1.755E-03 | -3.480E-03 | -2.580E-04 | -1.976E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.7 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 40.02 | mm | 0.32 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 14.52 | mm | 0.116 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -22.34 | mm | 0.179 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -256.57 | mm | 2.05 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -22.78 | mm | 0.182 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 10.11 | mm | 0.0809 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 100.36 | mm | 0.803 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -11.01 | mm | 0.0881 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 39.8 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 14.66 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 14.668.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f`: printed 12.7, calculated 12.84. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element2`: printed 14.52, calculated 14.65. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element4`: printed -256.57, calculated -258.6. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element5`: printed -22.78, calculated -23.09. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element6`: printed 10.11, calculated 10.23. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element7`: printed 100.36, calculated 101.4. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element8`: printed -11.01, calculated -11.13. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI has not compared this file yet.
