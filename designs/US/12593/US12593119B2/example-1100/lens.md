# Camera lens with Forbes surfaces, 7 elements, 12.1 mm, f/2

- lens: US12593119B2/example-1100
- source: US12593119B2
- example: Example 1100, tables 23, 24, 1
- type: camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.1
- f_number: 2
- half_field_deg: 41.2
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 7
elements with 14 surfaces with Forbes Qcon polynomials up to order 16. The focal length is 12.1 mm
at f/2, with a half field of 41.2 degrees. It is a phone camera that pops out: when it is off, the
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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.201 | air | S1 in the patent, stop |
| 2 | 4.329 | 1.587 | 1.53 / 56.16 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 15.838 | 0.176 | air | S3 in the patent, Forbes Qcon |
| 4 | 64.604 | 0.33 | 1.65 / 21.78 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 12.145 | 0.391 | air | S5 in the patent, Forbes Qcon |
| 6 | 7.748 | 0.38 | 1.64 / 23.37 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 8.23 | 0.615 | air | S7 in the patent, Forbes Qcon |
| 8 | -3026.741 | 0.4 | 1.75 / 27.71 | S8 in the patent, element 4, Forbes Qcon |
| 9 | -37.597 | 0.55 | air | S9 in the patent, Forbes Qcon |
| 10 | -6.299 | 0.4 | 1.64 / 23.37 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -13.887 | 0.494 | air | S11 in the patent, Forbes Qcon |
| 12 | -65.179 | 1.08 | 1.75 / 52.43 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -7.864 | 5.2 | air | S13 in the patent, Forbes Qcon |
| 14 | -9.837 | 1.387 | 1.54 / 55.99 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 13.788 | 0.193 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.61 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.435 | 6.800E-03 | -2.002E-02 | -1.794E-02 | -9.577E-03 | -4.170E-03 | -1.271E-03 | -2.922E-04 |
| 3 | 0 | 3.346 | -1.344E-01 | 6.154E-03 | -1.069E-02 | -5.257E-03 | -1.060E-03 | -9.981E-04 | -2.532E-04 |
| 4 | 0 | 3.296 | 3.472E-01 | 6.961E-03 | 1.856E-02 | 8.602E-04 | 1.403E-03 | -9.479E-04 | -2.192E-04 |
| 5 | 0 | 3.185 | 4.529E-01 | -1.527E-02 | 7.381E-03 | -4.863E-03 | -2.441E-03 | -1.600E-03 | -3.275E-04 |
| 6 | 0 | 3.107 | -3.209E-01 | 6.810E-02 | -2.046E-02 | -2.222E-02 | -8.996E-03 | -1.789E-03 | -1.665E-04 |
| 7 | 0 | 3.009 | -3.312E-01 | 4.847E-02 | -3.047E-02 | -3.037E-02 | -1.411E-02 | -3.771E-03 | -5.864E-04 |
| 8 | 0 | 2.977 | -4.778E-01 | -3.186E-02 | 1.913E-02 | 2.793E-03 | -1.543E-03 | -1.700E-04 | 1.237E-04 |
| 9 | 0 | 2.964 | -1.901E-01 | 1.328E-04 | 2.573E-02 | 1.134E-02 | 2.869E-03 | 1.063E-03 | 2.493E-04 |
| 10 | 0 | 3.051 | 3.018E-01 | 2.468E-02 | -1.563E-02 | 2.174E-03 | 1.739E-04 | 2.560E-04 | -1.756E-04 |
| 11 | 0 | 3.473 | 1.133E-01 | 6.276E-02 | -3.039E-02 | -4.606E-04 | -3.692E-04 | 7.370E-04 | -4.804E-04 |
| 12 | 0 | 4.053 | -6.073E-01 | 1.253E-01 | 2.681E-02 | -2.082E-03 | -3.331E-03 | 4.442E-04 | 1.214E-04 |
| 13 | 0 | 4.416 | -1.486E-01 | 2.059E-01 | 1.320E-01 | 4.297E-02 | 1.196E-02 | 3.543E-03 | 7.783E-04 |
| 14 | 0 | 7.963 | 9.061E-02 | 1.119E+00 | -2.440E-01 | 1.567E-02 | 0 | 0 | 0 |
| 15 | 0 | 9.619 | -8.108E+00 | 1.368E+00 | -5.642E-02 | -3.287E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.1 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 10.63 | mm | 0.085 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -22.89 | mm | 0.183 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 156.79 | mm | 1.25 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 50.54 | mm | 0.404 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -18.25 | mm | 0.146 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 11.73 | mm | 0.0938 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -10.29 | mm | 0.0823 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.2 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 14.01 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 14.003.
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
- **Doubtful values** `f_element1` (calculated 10.73), `f_element3` (calculated 158.1), `f_element6`
  (calculated 11.83): the focal lengths of this patent do not belong to the d line, although the
  table gives indices without naming another line. With the indices at 0.555 µm, estimated from the
  Abbe numbers, all of these agree.
- **Doubtful value** `f`: printed 12.1, calculated 12.32. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element7`: printed -10.29, calculated -10.42. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `ih`: printed 10.75, calculated 10.51. The missing terms named above may be the
  cause.
- A second AI compared the numbers with the source. They agree, but the patent leaves a question
  open, see above.
