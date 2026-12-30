# Miniature camera lens, 6 elements, 7.59 mm

- lens: US11550131B2/example-8
- source: US11550131B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.59
- f_number: not given
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Imaging apparatus and
electronic device". It has 6 elements and twelve aspheric surfaces. The focal length is 7.59 mm,
with a half field of 20.9 degrees. It is the long-focus lens of a phone with three cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.8518 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6546 | 1.0675 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.2213 | 0.1506 | air | asphere |
| 3 | 7.0268 | 0.2413 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.6129 | 0.3507 | air | asphere |
| 5 | infinity | 0.1502 | air |  |
| 6 | 13.5592 | 0.231 | 1.68 / 19.2 | element 3, asphere |
| 7 | 14.1432 | 0.2111 | air | asphere |
| 8 | 11.155 | 0.231 | 1.55 / 56.1 | element 4, asphere |
| 9 | 5.8241 | 1.155 | air | asphere |
| 10 | -11.4741 | 0.242 | 1.55 / 56.1 | element 5, asphere |
| 11 | 7.029 | 0.7571 | air | asphere |
| 12 | -5.4184 | 0.9316 | 1.67 / 20.3 | element 6, asphere |
| 13 | -5.83 | 0.2064 | air | asphere |
| 14 | infinity | 0.121 | 1.52 / 64.2 | plate |
| 15 | infinity | 0.2776 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1558 | 5.0891E-03 | -8.2526E-03 | 3.398E-02 | -6.922E-02 | 8.6464E-02 | -6.5354E-02 | 2.8914E-02 | -6.7501E-03 | 6.1137E-04 |
| 2 | -4.5643 | 9.3976E-03 | 7.7141E-03 | 6.9873E-03 | -2.3156E-02 | 1.2609E-02 | 1.0023E-02 | -1.7634E-02 | 8.592E-03 | -1.4181E-03 |
| 3 | 22.4303 | -3.3031E-02 | 9.5577E-02 | -1.7198E-01 | 4.7079E-01 | -9.2585E-01 | 1.1183E+00 | -8.0212E-01 | 3.1132E-01 | -4.9871E-02 |
| 4 | 3.556 | -5.0973E-02 | 1.746E-01 | -4.7798E-01 | 1.2007E+00 | -5.7691E-01 | -3.5384E+00 | 8.2466E+00 | -7.2841E+00 | 2.4012E+00 |
| 6 | 50.0057 | -1.9876E-02 | -3.782E-02 | 4.3477E-01 | -1.5291E+00 | 4.7256E+00 | -9.3775E+00 | 1.0897E+01 | -6.8309E+00 | 1.7815E+00 |
| 7 | 57.7075 | 2.7455E-02 | -3.7402E-02 | -4.1631E-02 | 1.0636E+00 | -1.9143E+00 | 2.521E-01 | 3.3502E+00 | -4.1886E+00 | 1.5756E+00 |
| 8 | 98.9692 | 3.5375E-02 | -1.9463E-01 | 2.1681E-01 | 5.4234E-01 | -1.8829E+00 | 2.8321E+00 | -2.2311E+00 | 8.2568E-01 | -1.0326E-01 |
| 9 | 20.6955 | 1.4643E-02 | -2.4715E-01 | 1.0308E+00 | -3.5839E+00 | 8.661E+00 | -1.3146E+01 | 1.2022E+01 | -6.0078E+00 | 1.2515E+00 |
| 10 | 62.8676 | -1.6335E-01 | 9.7823E-02 | -5.3597E-02 | -3.5501E-02 | 4.3885E-02 | -1.6619E-02 | -2.5397E-03 | 3.7175E-03 | -7.1646E-04 |
| 11 | -38.3419 | -1.3021E-01 | 1.1683E-01 | -5.7282E-02 | -2.4848E-02 | 5.4024E-02 | -3.6295E-02 | 1.2792E-02 | -2.3382E-03 | 1.7302E-04 |
| 12 | -52.7062 | -4.4621E-02 | 3.0543E-02 | -8.0706E-03 | 2.641E-03 | -1.1566E-03 | 3.1494E-04 | -4.5702E-05 | 3.3454E-06 | -9.6618E-08 |
| 13 | -10 | -3.2266E-02 | 2.1258E-03 | 6.3524E-03 | -7.1518E-03 | 4.032E-03 | -1.1982E-03 | 1.9304E-04 | -1.6007E-05 | 5.4106E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.59 | mm | 0.17 | printed | table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 7.441 mm and the patent prints 7.59. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding (1.517, 1.547,
  1.666, 1.677), taken from the printed focal lengths of the single lenses, it is 7.553 mm.
- Real rays at 60 % of the aperture meet within 4.1 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The text prints -1.3785E-01 for A6 of surface 9. With -4.3785E-01 real rays meet and with the
  printed number they do not; no other digit, sign or power of ten in the table does the same.
- The aspheric terms are printed for the height in units of 1.1 mm without saying so: taken as they
  stand rays do not focus, divided by 1.1 to the power of the term they meet. The table here has the
  divided terms. (The makers seem to have scaled a finished design by 1.1 and multiplied each term
  with it only once.)
- The table was read by an AI from the text of the patent and traced before it was taken.
