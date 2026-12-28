# Camera lens with Forbes surfaces, 7 elements, 12.6 mm, f/2

- lens: US12593119B2/example-1300
- source: US12593119B2
- example: Example 1300, tables 29, 30, 1
- type: camera lens
- elements: 7
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.6
- f_number: 2
- half_field_deg: 39.3
- wavelength_um: 0.555
- reading: AI

## Description

A camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It has 7
elements with 14 surfaces with Forbes Qcon polynomials up to order 10. The focal length is 12.6 mm
at f/2, with a half field of 39.3 degrees. It is a phone camera that pops out: when it is off, the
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
- Entrance pupil diameter: 6.3.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.903 | air | S1 in the patent, stop |
| 2 | 5.615 | 0.901 | 1.54 / 55.99 | S2 in the patent, element 1, Forbes Qcon |
| 3 | 7.961 | 0.627 | air | S3 in the patent, Forbes Qcon |
| 4 | 5.836 | 0.329 | 1.67 / 19.44 | S4 in the patent, element 2, Forbes Qcon |
| 5 | 5.22 | 0.289 | air | S5 in the patent, Forbes Qcon |
| 6 | 12.044 | 0.706 | 1.55 / 56.02 | S6 in the patent, element 3, Forbes Qcon |
| 7 | -225.315 | 1.006 | air | S7 in the patent, Forbes Qcon |
| 8 | -3.849 | 0.33 | 1.67 / 19.44 | S8 in the patent, element 4, Forbes Qcon |
| 9 | -5.713 | 0.182 | air | S9 in the patent, Forbes Qcon |
| 10 | -4.241 | 0.331 | 1.67 / 19.44 | S10 in the patent, element 5, Forbes Qcon |
| 11 | -4.465 | 0.148 | air | S11 in the patent, Forbes Qcon |
| 12 | 25.56 | 1.323 | 1.57 / 37.43 | S12 in the patent, element 6, Forbes Qcon |
| 13 | -9.583 | 7.79 | air | S13 in the patent, Forbes Qcon |
| 14 | -11.028 | 1.532 | 1.64 / 23.66 | S14 in the patent, element 7, Forbes Qcon |
| 15 | 42.148 | 0.272 | air | S15 in the patent, Forbes Qcon |
| 16 | infinity | 0.21 | 1.52 / 64.17 | S16 in the patent |
| 17 | infinity | 0.41 | air | S17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.229 | -1.235E-02 | 4.715E-03 | 9.662E-04 | 1.386E-04 |
| 3 | 0 | 3.225 | -2.368E-01 | -2.926E-03 | -1.557E-04 | 1.368E-04 |
| 4 | 0 | 3.237 | -1.043E+00 | 2.199E-02 | 6.547E-03 | 2.206E-04 |
| 5 | 0 | 3.31 | -1.243E+00 | 1.930E-02 | 5.252E-03 | -2.858E-04 |
| 6 | 0 | 3.317 | -5.969E-01 | -3.406E-02 | -7.316E-03 | -2.547E-03 |
| 7 | 0 | 3.397 | -5.013E-01 | -1.798E-02 | -5.619E-03 | -2.550E-03 |
| 8 | 0 | 3.397 | 5.778E-01 | 5.399E-02 | -8.323E-04 | -7.149E-04 |
| 9 | 0 | 3.607 | 2.081E-01 | 1.736E-02 | -3.999E-02 | -1.142E-03 |
| 10 | 0 | 3.628 | 1.154E+00 | 1.023E-02 | 8.780E-03 | 3.538E-04 |
| 11 | 0 | 3.692 | 1.162E+00 | 2.182E-02 | 3.335E-02 | 6.836E-04 |
| 12 | 0 | 3.774 | -9.166E-01 | -7.666E-02 | -1.886E-02 | -5.092E-04 |
| 13 | 0 | 4.091 | -6.129E-01 | -1.144E-01 | -1.873E-02 | -1.030E-03 |
| 14 | 0 | 7.553 | -8.439E-01 | 5.216E-01 | -3.266E-02 | -2.044E-03 |
| 15 | 0 | 9.358 | -2.860E+00 | 3.162E-01 | 5.330E-02 | 7.525E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.6 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 30.68 | mm | 0.245 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -93.33 | mm | 0.747 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 20.88 | mm | 0.167 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -18.81 | mm | 0.15 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -307.83 | mm | 2.46 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 12.42 | mm | 0.0994 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -13.47 | mm | 0.108 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 39.3 deg | 10.75 | mm | 0.215 | printed | tables and text next to them |

## Printed but not compared

- Total length 16.39 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 16.386.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length is up to 4.6% off, because the indices are printed with only two decimals. The
  axis is sharp if the image plane is moved to the best focus, by up to 0.33 mm.
- The space that collapses when the camera is off is that of the working state.
- Table 29 calls the surfaces even aspheres, but table 30 has normalization radii and Forbes terms,
  and read that way the axis is sharp.
- **Doubtful value** `f`: printed 12.6, calculated 13.17. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element1`: printed 30.68, calculated 31.1. The indices are printed with two
  decimals, which is enough to explain it.
- A second AI compared the numbers with the source and found no mistake.
