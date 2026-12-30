# Miniature camera lens, 6 elements, 4.76 mm, f/1.5

- lens: US11914112B2/example-8
- source: US11914112B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.5
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.76 mm at f/1.5, with a half field of 39
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4107 | air | stop |
| 2 | 1.9957 | 0.575 | 1.544 / 55.86 | element 1, asphere |
| 3 | 2.4000 | 0.0933 | air | asphere |
| 4 | 2.1235 | 0.6071 | 1.544 / 55.86 | element 2, asphere |
| 5 | 7.9000 | 0.03 | air | asphere |
| 6 | 27.9556 | 0.25 | 1.671 / 19.48 | element 3, asphere |
| 7 | 5.7272 | 0.3797 | air | asphere |
| 8 | 5.5830 | 0.326 | 1.671 / 19.48 | element 4, asphere |
| 9 | 6.5403 | 0.4791 | air | asphere |
| 10 | -7.7668 | 0.4962 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.4301 | 0.1246 | air | asphere |
| 12 | infinity | 0.4 | 1.661 / 20.37 | filter or cover glass, asphere |
| 13 | infinity | 0.2318 | air | asphere |
| 14 | 8.1692 | 0.48 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.6738 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.8545408 | -9.733587E-04 | -1.745493E-02 | 5.751364E-02 | -1.29247E-01 | 1.57765E-01 | -1.164003E-01 | 5.053526E-02 | -1.177586E-02 | 1.131975E-03 |
| 3 | -19.68625 | 6.835843E-02 | -1.739687E-01 | 8.239434E-02 | 5.540121E-02 | -9.353644E-02 | 5.609571E-02 | -1.769711E-02 | 2.767305E-03 | -1.536944E-04 |
| 4 | -11.44706 | 5.747825E-02 | -9.054763E-02 | -3.813965E-02 | 8.752429E-02 | 5.871093E-02 | -1.536973E-01 | 1.062134E-01 | -3.34733E-02 | 4.109167E-03 |
| 5 | 0 | -1.29133E-01 | 4.214031E-02 | 5.630412E-02 | 2.749081E-01 | -8.09993E-01 | 8.461634E-01 | -4.405203E-01 | 1.153043E-01 | -1.211923E-02 |
| 6 | 0 | -1.190912E-01 | 2.260608E-01 | -2.952742E-01 | 7.520757E-01 | -1.347761E+00 | 1.279628E+00 | -6.573125E-01 | 1.751156E-01 | -1.903887E-02 |
| 7 | 2.273931 | -2.10642E-02 | 1.688709E-01 | -1.729928E-01 | 2.628245E-02 | 2.049459E-01 | -3.824796E-01 | 3.510008E-01 | -1.644881E-01 | 3.163673E-02 |
| 8 | -4.691611 | -8.514209E-02 | -1.510136E-02 | 9.607961E-02 | -1.818491E-01 | 1.715618E-01 | -8.684838E-02 | 1.810031E-02 | 0 | 0 |
| 9 | -0.2374155 | -7.793831E-02 | 1.418414E-02 | -3.429294E-02 | 3.643009E-02 | -2.308148E-02 | 6.318187E-03 | -2.660419E-04 | 0 | 0 |
| 10 | -0.4037067 | 8.957518E-03 | 2.038801E-02 | -7.075564E-02 | 5.97134E-02 | -2.764974E-02 | 5.995413E-03 | -3.952858E-04 | 0 | 0 |
| 11 | -5.724413 | 1.0206E-01 | -2.280711E-01 | 2.142919E-01 | -1.198699E-01 | 4.046513E-02 | -7.553717E-03 | 5.922711E-04 | 0 | 0 |
| 12 | 0 | 1.832165E-01 | -3.229402E-01 | 2.226415E-01 | -9.232555E-02 | 2.263471E-02 | -2.979894E-03 | 1.632166E-04 | 0 | 0 |
| 13 | 0 | 1.227451E-01 | -1.920293E-01 | 1.107136E-01 | -3.652889E-02 | 6.968088E-03 | -7.026578E-04 | 2.884144E-05 | 0 | 0 |
| 14 | 5.051585 | -2.239277E-01 | 1.000785E-01 | -2.402395E-02 | 3.519721E-03 | -3.144935E-04 | 1.579445E-05 | -3.432192E-07 | 0 | 0 |
| 15 | -8.871487 | -1.12004E-01 | 5.330926E-02 | -1.553288E-02 | 2.776633E-03 | -2.990374E-04 | 1.75829E-05 | -4.276717E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
- Field: the patent also prints the image height 3.93 mm.
