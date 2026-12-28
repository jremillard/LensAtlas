# Camera lens with Forbes surfaces, 7 elements, 12.1 mm, f/2

- lens: US12593119B2/example-1200
- source: US12593119B2
- example: Example 1200, tables 26, 27, 1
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
elements with 14 surfaces with Forbes Qcon polynomials up to order 20. The focal length is 12.1 mm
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
| 1 | infinity | -1.092 | air | S1 in the patent, stop |
| 2 | 4.769 | 1.352 | 1.54 / 55.91 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 17.232 | 0.236 | air | S3 in the patent, Forbes Qcon |
| 4 | 12.713 | 0.33 | 1.66 / 20.27 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 7.922 | 0.208 | air | S5 in the patent, Forbes Qcon |
| 6 | 12.337 | 0.415 | 1.54 / 56.41 | S6 in the patent, element 3, Forbes Qcon |
| 7 | 14.124 | 0.897 | air | S7 in the patent, Forbes Qcon |
| 8 | 33.441 | 0.399 | 1.67 / 19.44 | S8 in the patent, element 4, Forbes Qcon |
| 9 | 22.206 | 0.474 | air | S9 in the patent, Forbes Qcon |
| 10 | -11.659 | 0.655 | 1.57 / 37.43 | S10 in the patent, element 5, Forbes Qcon |
| 11 | 18.942 | 0.332 | air | S11 in the patent, Forbes Qcon |
| 12 | 8.13 | 0.886 | 1.52 / 56.49 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -7.161 | 5.2 | air | S13 in the patent, Forbes Qcon |
| 14 | -10.75 | 1.512 | 1.54 / 55.84 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 10.232 | 0.29 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.61 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.625 | 2.026E-01 | 8.199E-02 | 2.304E-02 | 4.348E-03 | 3.581E-04 | 0 | 0 | 0 | 0 |
| 3 | 0 | 3.354 | 1.816E-02 | 4.501E-02 | 1.005E-04 | 3.441E-03 | 9.607E-04 | 1.543E-04 | 0 | 0 | 0 |
| 4 | 0 | 3.35 | -1.194E-01 | 6.618E-02 | 1.455E-02 | 8.102E-03 | 2.093E-04 | -8.588E-04 | 0 | 0 | 0 |
| 5 | 0 | 3.308 | -1.402E-01 | 3.525E-02 | 1.938E-02 | 3.259E-03 | -1.593E-04 | -8.193E-04 | 0 | 0 | 0 |
| 6 | 0 | 3.308 | 3.506E-01 | 6.438E-02 | -3.239E-02 | -1.571E-02 | 9.074E-04 | 1.072E-03 | 0 | 0 | 0 |
| 7 | 0 | 3.183 | 2.955E-01 | 6.134E-02 | -4.671E-02 | -2.408E-02 | -4.734E-03 | -9.441E-05 | 0 | 0 | 0 |
| 8 | 0 | 3.183 | -1.145E+00 | 2.052E-03 | 1.657E-02 | -4.672E-04 | 2.554E-04 | 1.030E-03 | 0 | 0 | 0 |
| 9 | 0 | 3.755 | -8.645E-01 | 3.255E-01 | 9.233E-02 | 2.749E-02 | 1.530E-02 | 5.659E-03 | -7.614E-04 | 0 | 0 |
| 10 | 0 | 4.113 | -8.324E-02 | 4.451E-01 | 1.688E-01 | 2.217E-01 | 9.458E-02 | 3.658E-02 | 2.670E-03 | 1.391E-03 | 0 |
| 11 | 0 | 4.327 | -2.554E+00 | 5.919E-01 | -6.482E-02 | 9.881E-02 | 2.500E-02 | 3.472E-02 | 1.155E-02 | 5.493E-03 | 0 |
| 12 | 0 | 4.632 | -3.445E+00 | 2.696E-01 | 1.141E-02 | 2.475E-02 | -2.345E-02 | -4.521E-03 | -4.322E-03 | -5.488E-04 | 0 |
| 13 | 0 | 5.112 | -1.545E-01 | -1.860E-01 | -6.736E-02 | -1.039E-02 | 1.387E-01 | 1.057E-01 | 3.310E-02 | 1.565E-03 | -6.534E-04 |
| 14 | 0 | 9.049 | 9.589E-01 | 1.376E+00 | -6.918E-01 | 1.024E-01 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | 9.922 | -1.135E+01 | 1.231E+00 | -2.802E-01 | -3.718E-02 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.1 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 11.62 | mm | 0.093 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -32.44 | mm | 0.26 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 166.99 | mm | 1.34 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -99.32 | mm | 0.795 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -12.59 | mm | 0.101 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 7.51 | mm | 0.0601 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -9.37 | mm | 0.075 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.2 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 14 mm from the first lens to the image. It is the sum of the thicknesses, which gives
  14.006.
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
- **Misprint corrected** at surface 10 (S10 in the patent): the radius is printed without its minus
  sign here. US12834013B2 of the same family has the minus, and only with it the focal lengths
  follow.
- **Doubtful values** `f_element2` (calculated -32.75), `f_element7` (calculated -9.469): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `f_element1`: printed 11.62, calculated 11.76. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `ih`: printed 10.75, calculated 10.41. The missing terms named above may be the
  cause.
- A second AI compared the numbers with the source. They agree, but the patent leaves a question
  open, see above.
