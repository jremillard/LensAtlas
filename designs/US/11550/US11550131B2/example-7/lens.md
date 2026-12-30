# Miniature camera lens, 6 elements, 7.5 mm

- lens: US11550131B2/example-7
- source: US11550131B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: not given
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Imaging apparatus and
electronic device". It has 6 elements and twelve aspheric surfaces. The focal length is 7.5 mm, with
a half field of 21.1 degrees. It is the long-focus lens of a phone with three cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.8597 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 21.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6516 | 1.0671 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.9191 | 0.1506 | air | asphere |
| 3 | 6.9733 | 0.2494 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.6587 | 0.3806 | air | asphere |
| 5 | infinity | 0.1502 | air |  |
| 6 | 13.6454 | 0.231 | 1.68 / 19.2 | element 3, asphere |
| 7 | 10.1344 | 0.27 | air | asphere |
| 8 | 11.5653 | 0.231 | 1.55 / 56.1 | element 4, asphere |
| 9 | 6.4013 | 1.155 | air | asphere |
| 10 | -13.3384 | 0.242 | 1.55 / 56.1 | element 5, asphere |
| 11 | 6.4297 | 0.6319 | air | asphere |
| 12 | -5.7484 | 0.9602 | 1.67 / 20.3 | element 6, asphere |
| 13 | -4.9101 | 0.2064 | air | asphere |
| 14 | infinity | 0.121 | 1.52 / 64.2 | plate |
| 15 | infinity | 0.2776 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1559 | 5.0939E-03 | -8.3316E-03 | 3.4386E-02 | -7.0666E-02 | 8.906E-02 | -6.8055E-02 | 3.0525E-02 | -7.2537E-03 | 6.7573E-04 |
| 2 | -3.1082 | 9.4625E-03 | 7.8445E-03 | 5.8477E-03 | -1.9524E-02 | 6.5176E-03 | 1.5971E-02 | -2.0969E-02 | 9.5706E-03 | -1.5325E-03 |
| 3 | 22.05 | -3.3495E-02 | 9.5272E-02 | -1.6601E-01 | 4.4372E-01 | -8.6623E-01 | 1.0433E+00 | -7.4793E-01 | 2.9027E-01 | -4.645E-02 |
| 4 | 3.5367 | -5.2203E-02 | 1.9978E-01 | -6.6211E-01 | 2.014E+00 | -2.7986E+00 | 2.5865E-01 | 4.2623E+00 | -4.9339E+00 | 1.8016E+00 |
| 6 | 40.1001 | -2.4923E-02 | 2.3714E-02 | 2.6377E-02 | 1.2581E-01 | 4.7116E-01 | -2.4613E+00 | 4.0122E+00 | -3.0137E+00 | 8.8404E-01 |
| 7 | 29.656 | 2.7245E-02 | -3.7554E-02 | -2.2724E-02 | 8.8505E-01 | -1.5537E+00 | 2.7826E-01 | 2.3615E+00 | -2.9754E+00 | 1.1236E+00 |
| 8 | 97.4207 | 5.5325E-02 | -3.117E-01 | 6.1728E-01 | -7.2929E-01 | 8.3765E-01 | -7.4136E-01 | 4.6592E-01 | -2.175E-01 | 5.1933E-02 |
| 9 | 21.3064 | 4.2754E-02 | -3.3905E-01 | 1.1296E+00 | -3.17E+00 | 6.5256E+00 | -8.6644E+00 | 7.0249E+00 | -3.143E+00 | 5.9004E-01 |
| 10 | 88.8797 | -1.0329E-01 | -6.1375E-02 | 1.1691E-01 | -1.212E-01 | 4.4309E-02 | 1.6772E-02 | -2.5001E-02 | 9.9491E-03 | -1.3556E-03 |
| 11 | -35.3102 | -5.656E-02 | -6.3001E-02 | 1.3466E-01 | -1.4551E-01 | 9.7224E-02 | -4.162E-02 | 1.0974E-02 | -1.6097E-03 | 9.9294E-05 |
| 12 | -48.7896 | -9.9242E-03 | -4.465E-03 | 1.0095E-02 | -3.9403E-03 | 5.3912E-04 | 3.476E-05 | -2.0675E-05 | 2.5E-06 | -1.0702E-07 |
| 13 | -10 | -2.3864E-02 | 4.0924E-04 | -1.3016E-03 | 1.1933E-03 | -1.2108E-04 | -5.2666E-05 | 1.4146E-05 | -1.259E-06 | 3.9093E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.15 | printed | table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 7.367 mm and the patent prints 7.5. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.666, 1.678), taken from the printed focal lengths of the single lenses, it is 7.52 mm.
- Real rays at 60 % of the aperture meet within 2.6 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The aspheric terms are printed for the height in units of 1.1 mm without saying so: taken as they
  stand rays do not focus, divided by 1.1 to the power of the term they meet. The table here has the
  divided terms. (The makers seem to have scaled a finished design by 1.1 and multiplied each term
  with it only once.)
- The table was read by an AI from the text of the patent and traced before it was taken.
