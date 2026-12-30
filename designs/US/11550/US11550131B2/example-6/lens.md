# Miniature camera lens, 6 elements, 7.43 mm

- lens: US11550131B2/example-6
- source: US11550131B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.43
- f_number: not given
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Imaging apparatus and
electronic device". It has 6 elements and twelve aspheric surfaces. The focal length is 7.43 mm,
with a half field of 21.3 degrees. It is the long-focus lens of a phone with three cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.8368 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 21.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6517 | 1.0617 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.5418 | 0.1594 | air | asphere |
| 3 | 6.9318 | 0.2591 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.6385 | 0.3681 | air | asphere |
| 5 | infinity | 0.1502 | air |  |
| 6 | 13.2028 | 0.2394 | 1.68 / 19.2 | element 3, asphere |
| 7 | 10.6834 | 0.3078 | air | asphere |
| 8 | 12.415 | 0.231 | 1.55 / 56.1 | element 4, asphere |
| 9 | 6.9931 | 1.155 | air | asphere |
| 10 | -14.3858 | 0.2345 | 1.55 / 56.1 | element 5, asphere |
| 11 | 5.4704 | 0.6481 | air | asphere |
| 12 | -6.6398 | 1.1031 | 1.67 / 20.3 | element 6, asphere |
| 13 | -5.6702 | 0.033 | air | asphere |
| 14 | infinity | 0.231 | 1.52 / 64.2 | plate |
| 15 | infinity | 0.1427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1592 | 4.8685E-03 | -7.8067E-03 | 3.3772E-02 | -7.2563E-02 | 9.4512E-02 | -7.4209E-02 | 3.4163E-02 | -8.367E-03 | 8.1323E-04 |
| 2 | -4.6173 | 9.7377E-03 | 7.9653E-03 | 5.0667E-03 | -1.6031E-02 | -2.2623E-03 | 2.8208E-02 | -3.0623E-02 | 1.3476E-02 | -2.1553E-03 |
| 3 | 21.3006 | -3.426E-02 | 1.0302E-01 | -1.88E-01 | 5.0857E-01 | -1.0139E+00 | 1.2434E+00 | -9.0518E-01 | 3.5664E-01 | -5.8027E-02 |
| 4 | 3.5073 | -5.7783E-02 | 2.6496E-01 | -1.1707E+00 | 4.5348E+00 | -1.0228E+01 | 1.3328E+01 | -9.2464E+00 | 2.6222E+00 | 3.8595E-02 |
| 6 | 38.1963 | -3.1849E-02 | 6.4835E-02 | -1.4525E-01 | 9.2596E-01 | -2.2439E+00 | 3.0309E+00 | -2.3752E+00 | 9.4376E-01 | -1.2518E-01 |
| 7 | 9.5695 | 2.4691E-02 | -8.4236E-02 | 4.8256E-01 | -1.1902E+00 | 2.8557E+00 | -4.8856E+00 | 5.3004E+00 | -3.3429E+00 | 9.2149E-01 |
| 8 | 99 | 5.7876E-02 | -3.1232E-01 | 6.6972E-01 | -1.1241E+00 | 1.7204E+00 | -1.7801E+00 | 1.131E+00 | -4.2006E-01 | 7.115E-02 |
| 9 | 18.2215 | 4.6067E-02 | -1.7854E-01 | 1.4049E-01 | 1.303E-01 | -3.4469E-01 | 3.0051E-01 | -7.1269E-02 | -4.4966E-02 | 2.029E-02 |
| 10 | 98.5705 | -1.15E-01 | 1.0173E-01 | -2.3305E-01 | 2.6901E-01 | -2.1748E-01 | 1.1991E-01 | -4.3128E-02 | 9.3595E-03 | -9.2159E-04 |
| 11 | -33.827 | -7.4961E-02 | 9.4019E-02 | -1.4863E-01 | 1.2332E-01 | -6.1528E-02 | 1.8391E-02 | -3.0011E-03 | 1.9874E-04 | 1.1223E-06 |
| 12 | -99 | -4.6281E-02 | 5.748E-02 | -3.7941E-02 | 1.5943E-02 | -4.464E-03 | 8.3107E-04 | -9.7933E-05 | 6.6728E-06 | -1.9324E-07 |
| 13 | -10 | -4.932E-02 | 2.2437E-02 | -1.0408E-02 | 2.8943E-03 | -2.549E-04 | -6.0566E-05 | 1.7759E-05 | -1.7446E-06 | 6.1687E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.43 | mm | 0.16 | printed | table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 7.29 mm and the patent prints 7.43. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.667, 1.678), taken from the printed focal lengths of the single lenses, it is 7.42 mm.
- Real rays at 60 % of the aperture meet within 9.5 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The aspheric terms are printed for the height in units of 1.1 mm without saying so: taken as they
  stand rays do not focus, divided by 1.1 to the power of the term they meet. The table here has the
  divided terms. (The makers seem to have scaled a finished design by 1.1 and multiplied each term
  with it only once.)
- The table was read by an AI from the text of the patent and traced before it was taken.
