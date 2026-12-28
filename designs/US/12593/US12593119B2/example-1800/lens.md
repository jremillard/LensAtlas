# Miniature camera lens with Forbes surfaces, 8 elements, 8.78 mm, f/1.67

- lens: US12593119B2/example-1800
- source: US12593119B2
- example: Example 1800, tables 42, 43
- type: miniature camera lens
- elements: 8
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.78
- f_number: 1.67
- half_field_deg: 41.9
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It
has 8 elements with 16 surfaces with Forbes Qcon polynomials up to order 18. The focal length is
8.78 mm at f/1.67, with a half field of 41.9 degrees. It is a phone camera that pops out: when it is
off, the space before the last lens group or the image collapses. The table here is the working
state.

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
- Entrance pupil diameter: 5.2575.
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.606 | air | S1 in the patent, stop |
| 2 | 3.383 | 0.338 | 1.67 / 19.24 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 2.96 | 0.074 | air | S3 in the patent, Forbes Qcon |
| 4 | 3.089 | 0.769 | 1.54 / 55.93 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 2.753 | 0.123 | air | S5 in the patent, Forbes Qcon |
| 6 | 2.946 | 1.177 | 1.54 / 55.93 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 14.77 | 0.116 | air | S7 in the patent, Forbes Qcon |
| 8 | 5.956 | 0.328 | 1.67 / 19.24 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 5.359 | 1.004 | air | S9 in the patent, Forbes Qcon |
| 10 | 84.496 | 0.726 | 1.59 / 28.3 | S10 in the patent, element 5, Forbes Qcon |
| 11 | 20.085 | 0.492 | air | S11 in the patent, Forbes Qcon |
| 12 | -5.776 | 0.738 | 1.57 / 37.43 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -4.726 | 0.043 | air | S13 in the patent, Forbes Qcon |
| 14 | 4.275 | 1.041 | 1.54 / 55.93 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 23.788 | 0.503 | air | S15 in the patent, Forbes Qcon |
| 16 | -6.32 | 0.371 | 1.53 / 55.69 | S16 in the patent, element 8, Forbes Qcon |
| 17 | 8.54 | 1.981 | air | S17 in the patent, Forbes Qcon |
| 18 | infinity | 0.21 | 1.52 / 64.17 | S18 in the patent |
| 19 | infinity | 0.35 | air | S19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.645 | -5.332E-01 | -9.847E-02 | 1.486E-02 | -5.989E-04 | 6.638E-04 | -7.669E-04 | 1.771E-04 | 0 |
| 3 | 0 | 2.645 | -7.497E-01 | -1.451E-01 | 2.252E-02 | -8.303E-03 | 7.971E-04 | -1.137E-03 | 1.776E-04 | 0 |
| 4 | 0 | 2.686 | -3.438E-01 | -2.891E-03 | -2.226E-03 | -1.048E-02 | -2.871E-04 | -7.898E-04 | 5.210E-04 | 0 |
| 5 | 0 | 2.582 | -9.916E-01 | -1.475E-02 | -5.140E-02 | -6.855E-03 | -2.928E-03 | -1.823E-04 | -7.881E-04 | 0 |
| 6 | 0 | 2.49 | -3.264E-01 | 3.682E-02 | -1.668E-02 | -1.569E-03 | -1.816E-03 | -9.393E-05 | -2.978E-04 | 0 |
| 7 | 0 | 2.336 | -1.210E-02 | 6.992E-02 | -1.065E-02 | 2.242E-03 | -1.219E-03 | 4.561E-04 | 2.196E-05 | 0 |
| 8 | 0 | 2.262 | -3.234E-01 | 5.237E-02 | -1.548E-02 | 3.667E-03 | -4.628E-04 | 3.771E-04 | 4.859E-05 | 0 |
| 9 | 0 | 2.281 | -6.626E-02 | 5.126E-02 | -1.442E-03 | 3.867E-03 | 9.940E-04 | 4.421E-04 | 1.709E-04 | 0 |
| 10 | 0 | 2.591 | -6.915E-01 | -8.357E-02 | -5.558E-02 | -2.962E-02 | -1.269E-02 | -4.403E-03 | -8.491E-04 | 0 |
| 11 | 0 | 2.986 | -9.156E-01 | -2.864E-02 | 4.300E-02 | 6.817E-03 | -3.855E-03 | -4.598E-03 | -1.213E-03 | 0 |
| 12 | 0 | 3.208 | 1.640E-01 | -2.832E-01 | 9.804E-02 | 9.750E-03 | 5.204E-03 | -5.852E-03 | -1.176E-03 | 0 |
| 13 | 0 | 3.816 | 2.617E-01 | 1.640E-01 | -1.030E-01 | -3.797E-02 | -2.414E-03 | -5.348E-04 | 1.878E-03 | 0 |
| 14 | 0 | 4.034 | -4.573E+00 | 7.271E-01 | -8.859E-02 | -7.911E-02 | 1.230E-02 | 2.036E-03 | -2.439E-03 | 3.871E-04 |
| 15 | 0 | 4.375 | -1.991E+00 | 1.117E-01 | 6.020E-02 | -5.128E-02 | 3.270E-02 | -9.973E-03 | 3.421E-03 | -3.083E-05 |
| 16 | 0 | 5.25 | 1.32E+00 | 2.09E-01 | -5.88E-02 | 4.54E-02 | -3.45E-02 | 1.67E-02 | -3.79E-03 | 3.81E-04 |
| 17 | 0 | 5.45 | -3.47E+00 | 5.15E-01 | -1.31E-01 | 9.49E-02 | -4.42E-02 | 1.50E-02 | -7.86E-03 | 2.16E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.78 | mm | 0.0351 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -51.54 | mm | 0.412 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -243.32 | mm | 1.95 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.51 | mm | 0.0521 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -101.54 | mm | 0.812 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -44.77 | mm | 0.358 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 36.42 | mm | 0.291 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 9.37 | mm | 0.075 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -6.71 | mm | 0.0537 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.9 deg | 8 | mm | 0.16 | printed | tables and text next to them |

## Printed but not compared

- Total length 10.38 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 10.384.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length is up to 4.6% off, because the indices are printed with only two decimals. The
  axis is sharp if the image plane is moved to the best focus, by up to 0.33 mm.
- The space that collapses when the camera is off is that of the working state.
- The axis is still blurred by about 12 µm at the best focus, against about 100 µm with the printed
  sign, so another misprint may remain.
- **Misprints corrected**: surface 14 (S14 in the patent), Q0 (order 4): 4.573E+00 is printed,
  -4.573E+00 is used. With the printed sign the axis is much less sharp.
- **Doubtful values** `f_element1` (calculated -52), `f_element4` (calculated -102.4), `f_element7`
  (calculated 9.474): the focal lengths of this patent do not belong to the d line, although the
  table gives indices without naming another line. With the indices at 0.555 µm, estimated from the
  Abbe numbers, all of these agree.
- **Doubtful value** `f`: printed 8.78, calculated 8.923. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element2`: printed -243.32, calculated -237.3. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `f_element3`: printed 6.51, calculated 6.585. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element8`: printed -6.71, calculated -6.794. The indices are printed with
  two decimals, which is enough to explain it.
- A second AI compared the numbers with the source. What it found is corrected here: notes.
