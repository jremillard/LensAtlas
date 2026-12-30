# Miniature camera lens, 6 elements, 3.69 mm, f/1.8

- lens: US11550131B2/example-2
- source: US11550131B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.69
- f_number: 1.8
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Imaging apparatus and
electronic device". It has 6 elements and twelve aspheric surfaces. The focal length is 3.69 mm at
f/1.8, with a half field of 38.9 degrees. It is the macro lens of a phone with three cameras. It is
made for objects 90 mm away.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 90 from surface 1.
- Stop: -0.4067 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4204 | 0.6563 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.9837 | 0.1012 | air | asphere |
| 3 | 6.089 | 0.2119 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.9261 | 0.3113 | air | asphere |
| 5 | 11.1261 | 0.3301 | 1.55 / 56.1 | element 3, asphere |
| 6 | -25.8507 | 0.1396 | air | asphere |
| 7 | -4.3407 | 0.2791 | 1.67 / 24 | element 4, asphere |
| 8 | -14.3793 | 0.3114 | air | asphere |
| 9 | 2.5963 | 0.5443 | 1.64 / 24 | element 5, asphere |
| 10 | 6.214 | 0.4032 | air | asphere |
| 11 | 2.6241 | 0.4369 | 1.55 / 56.1 | element 6, asphere |
| 12 | 1.2744 | 0.1978 | air | asphere |
| 13 | infinity | 0.099 | 1.52 / 64.2 | plate |
| 14 | infinity | 0.5499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.3008 | 9.9186E-02 | 9.5345E-03 | -1.2702E-01 | 5.5903E-01 | -1.3494E+00 | 1.9319E+00 | -1.6457E+00 | 7.6325E-01 | -1.5217E-01 |
| 2 | 1.6816 | -1.2622E-01 | 1.397E-01 | -1.0526E-01 | 5.1136E-02 | -1.264E-01 | 1.982E-01 | -1.5094E-01 | 5.8177E-02 | -1.1351E-02 |
| 3 | -47.2537 | -2.0838E-01 | 3.8557E-01 | -5.7452E-01 | 2.2434E+00 | -7.2808E+00 | 1.3897E+01 | -1.5267E+01 | 9.0856E+00 | -2.2726E+00 |
| 4 | -4.8908 | -1.1613E-01 | 3.4958E-01 | -6.1533E-01 | 2.4824E+00 | -6.9136E+00 | 1.0198E+01 | -5.7074E+00 | -1.9706E+00 | 2.7815E+00 |
| 5 | 81.6701 | -1.2436E-01 | 5.7203E-02 | -5.3358E-01 | 6.4782E-01 | 2.3428E+00 | -1.2958E+01 | 2.5832E+01 | -2.4557E+01 | 9.3587E+00 |
| 6 | 99 | -1.544E-01 | 5.8466E-02 | 3.5731E-01 | -2.8535E+00 | 7.8065E+00 | -1.2005E+01 | 1.1322E+01 | -6.2469E+00 | 1.5517E+00 |
| 7 | 13.9814 | -2.7796E-01 | 2.6464E-01 | 9.2834E-01 | -4.429E+00 | 9.528E+00 | -1.116E+01 | 7.1516E+00 | -2.3185E+00 | 2.8613E-01 |
| 8 | -35.1105 | -3.3402E-01 | 2.7917E-01 | 3.0274E-01 | -1.4382E+00 | 2.6451E+00 | -2.6331E+00 | 1.4533E+00 | -4.2053E-01 | 5.0001E-02 |
| 9 | 0 | -1.1628E-01 | -4.0814E-02 | 9.4409E-02 | -1.2458E-01 | 1.0529E-01 | -5.5515E-02 | 1.7555E-02 | -2.9981E-03 | 2.1386E-04 |
| 10 | 2.1719 | -8.8554E-03 | -3.5074E-02 | -1.0709E-02 | 3.1447E-02 | -2.3935E-02 | 1.008E-02 | -2.4824E-03 | 3.4312E-04 | -1.9741E-05 |
| 11 | -0.3167 | -4.408E-01 | 3.0722E-01 | -1.7676E-01 | 7.6956E-02 | -2.2625E-02 | 4.3275E-03 | -5.1807E-04 | 3.5711E-05 | -1.0693E-06 |
| 12 | -5.5559 | -2.1204E-01 | 1.5063E-01 | -8.6325E-02 | 3.4473E-02 | -9.0642E-03 | 1.543E-03 | -1.6729E-04 | 1.0194E-05 | -2.7143E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.038 | printed | table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 3.657 mm and the patent prints 3.69. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding (1.517, 1.545,
  1.639, 1.666), taken from the printed focal lengths of the single lenses, it is 3.7 mm.
- Real rays at 60 % of the aperture meet within 5.8 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The aspheric terms are printed for the height in units of 0.9 mm without saying so: taken as they
  stand rays do not focus, divided by 0.9 to the power of the term they meet. The table here has the
  divided terms. (The makers seem to have scaled a finished design by 0.9 and multiplied each term
  with it only once.)
- The table was read by an AI from the text of the patent and traced before it was taken.
