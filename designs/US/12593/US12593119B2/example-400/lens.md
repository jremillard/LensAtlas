# Miniature camera lens with Forbes surfaces, 7 elements, 9.1 mm, f/2

- lens: US12593119B2/example-400
- source: US12593119B2
- example: Example 400, tables 2, 3, 1
- type: miniature camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.1
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It
has 7 elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 9.1
mm at f/2, with a half field of 38 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 4.55.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.763 | air | S1 in the patent, stop |
| 2 | 3.675 | 1.002 | 1.58 / 59.45 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 10.668 | 0.267 | air | S3 in the patent, Forbes Qcon |
| 4 | -17.802 | 0.33 | 1.65 / 21.78 | S4 in the patent, element 2, Forbes Qcon |
| 5 | -1173.735 | 0.139 | air | S5 in the patent, Forbes Qcon |
| 6 | 7.245 | 0.352 | 1.64 / 23.37 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 5.901 | 0.284 | air | S7 in the patent, Forbes Qcon |
| 8 | 5.005 | 0.335 | 1.75 / 27.71 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 5.712 | 0.486 | air | S9 in the patent, Forbes Qcon |
| 10 | -4.956 | 0.336 | 1.64 / 23.37 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -11.77 | 0.146 | air | S11 in the patent, Forbes Qcon |
| 12 | -14.425 | 0.876 | 1.75 / 52.43 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -4.165 | 4.54 | air | S13 in the patent, Forbes Qcon |
| 14 | -10.03 | 0.793 | 1.54 / 55.99 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 12.229 | 0.125 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.11 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.71 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.342 | 1.992E-02 | 7.027E-03 | 4.692E-04 | -5.328E-04 | -3.61E-04 | -1.36E-04 | -2.96E-05 |
| 3 | 0 | 2.281 | -5.697E-02 | 1.462E-03 | 2.110E-03 | -3.989E-04 | 7.90E-04 | 2.83E-04 | 6.35E-05 |
| 4 | 0 | 2.248 | 1.843E-01 | -4.516E-02 | 1.827E-02 | -1.692E-03 | 2.38E-03 | 4.36E-05 | 7.68E-05 |
| 5 | 0 | 2.171 | 1.687E-01 | -7.279E-02 | 2.341E-02 | -1.542E-03 | 2.54E-03 | -1.49E-04 | 2.04E-04 |
| 6 | 0 | 2.119 | -1.877E-01 | 7.502E-03 | 3.492E-04 | -5.703E-04 | 1.31E-03 | 3.76E-04 | 2.21E-04 |
| 7 | 0 | 2.052 | -2.883E-01 | 4.267E-02 | -1.419E-02 | -3.759E-03 | -8.29E-04 | 9.62E-05 | 6.19E-05 |
| 8 | 0 | 2.03 | -5.376E-01 | -3.317E-02 | 5.467E-03 | -2.216E-03 | -5.26E-04 | 7.02E-06 | 1.22E-04 |
| 9 | 0 | 2.021 | -1.957E-01 | -2.922E-02 | 3.914E-03 | -1.573E-03 | 1.52E-04 | 9.63E-06 | 1.36E-05 |
| 10 | 0 | 2.08 | 2.800E-01 | -1.450E-03 | -1.028E-02 | -1.068E-03 | 6.86E-04 | -2.64E-04 | -5.41E-05 |
| 11 | 0 | 2.368 | 9.984E-02 | 4.665E-03 | -3.114E-03 | -3.039E-03 | -3.31E-04 | -6.04E-04 | 1.17E-04 |
| 12 | 0 | 2.764 | 1.094E-01 | 4.434E-02 | -1.455E-02 | -1.017E-02 | -1.53E-03 | -4.08E-04 | 2.72E-04 |
| 13 | 0 | 3.011 | 5.529E-01 | 1.249E-01 | -1.748E-02 | -1.869E-02 | -1.79E-03 | 1.68E-03 | 5.66E-04 |
| 14 | 0 | 5.429 | -9.400E-01 | 5.873E-01 | -8.047E-02 | 1.904E-02 | -1.05E-02 | 2.40E-03 | -4.93E-05 |
| 15 | 0 | 6.558 | -4.270E+00 | 9.092E-01 | 1.250E-01 | 1.202E-01 | -1.51E-02 | 5.10E-03 | -3.73E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.1 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 9.1 | mm | 0.0728 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -27.6 | mm | 0.221 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -54.94 | mm | 0.44 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 44.59 | mm | 0.357 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -13.53 | mm | 0.108 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 7.46 | mm | 0.0597 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -9.95 | mm | 0.0796 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 38 deg | 7.15 | mm | 0.143 | printed | tables and text next to them |

## Printed but not compared

- Total length 10.83 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 10.831.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length and most focal lengths of the elements are 0.3 to 4.6% off, always in the same
  way: the indices are printed with only two decimals. The axis is sharp if the image plane is moved
  to the best focus.
- The space that collapses when the camera is off is that of the working state, from table 1.
- **Doubtful value** `f`: printed 9.1, calculated 9.205. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element1`: printed 9.1, calculated 9.183. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element5`: printed -13.53, calculated -13.64. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element6`: printed 7.46, calculated 7.532. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element7`: printed -9.95, calculated -10.08. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI has not compared this file yet.
