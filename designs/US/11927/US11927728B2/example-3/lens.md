# Miniature camera lens, 10 elements, 7.37 mm, f/1.6

- lens: US11927728B2/example-3
- source: US11927728B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.37
- f_number: 1.6
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.37 mm at f/1.6, with a half field of
38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.7529 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2946 | 0.8507 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.7118 | 0.1501 | air | asphere |
| 3 | 9.5116 | 0.32 | 1.67 / 20.4 | element 2, asphere |
| 4 | 18.5444 | 0.05 | air | asphere |
| 5 | 26.7578 | 0.32 | 1.67 / 20.4 | element 3, asphere |
| 6 | 5.9575 | 0.1593 | air | asphere |
| 7 | 3.5241 | 0.8894 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.5032 | 0.4233 | air | asphere |
| 9 | 8.1473 | 0.32 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.6854 | 0.4695 | air | asphere |
| 11 | -8.0006 | 0.4951 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.4518 | 0.05 | air | asphere |
| 13 | -29.1469 | 0.5985 | 1.68 / 19.2 | element 7, asphere |
| 14 | -26.6189 | 0.4285 | air | asphere |
| 15 | -25.001 | 0.8061 | 1.67 / 20.4 | element 8, asphere |
| 16 | -19.7977 | 0.606 | air | asphere |
| 17 | -6.8896 | 0.45 | 1.62 / 23.5 | element 9, asphere |
| 18 | -6.383 | 0.2243 | air | asphere |
| 19 | -3.4528 | 0.45 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.5207 | 0.2416 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | plate |
| 22 | infinity | 0.3876 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.331 | -2.3565E-04 | -8.0315E-05 | -4.7318E-04 | 3.2315E-04 | -1.5219E-04 | 3.9749E-05 | -5.9399E-06 | 4.8331E-07 | -1.5967E-08 |
| 2 | -47.8707 | 9.5889E-03 | -8.8852E-03 | 6.4349E-03 | -4.3126E-03 | 1.9223E-03 | -5.3001E-04 | 8.7135E-05 | -7.8077E-06 | 2.9409E-07 |
| 3 | -99 | -1.1508E-02 | 3.0095E-03 | 4.0279E-03 | -5.2178E-03 | 3.0561E-03 | -1.0215E-03 | 1.9499E-04 | -1.9675E-05 | 8.1319E-07 |
| 4 | 60.2097 | -1.1294E-02 | 1.9453E-02 | -2.0874E-02 | 1.3555E-02 | -5.1949E-03 | 1.1942E-03 | -1.6302E-04 | 1.2313E-05 | -4.0788E-07 |
| 5 | 97.617 | 2.0475E-02 | -3.5932E-03 | -1.5569E-02 | 1.6412E-02 | -8.2752E-03 | 2.4978E-03 | -4.5415E-04 | 4.5762E-05 | -1.9747E-06 |
| 6 | -39.9442 | 2.4505E-02 | -2.5619E-02 | 1.1112E-02 | -2.0858E-03 | -2.4354E-04 | 2.6429E-04 | -6.3323E-05 | 6.1313E-06 | -1.9248E-07 |
| 7 | -0.2618 | -1.4847E-02 | 2.8721E-03 | -4.705E-03 | 4.9478E-03 | -2.9851E-03 | 1.1319E-03 | -2.5632E-04 | 3.1689E-05 | -1.6597E-06 |
| 8 | 28.1838 | -1.2031E-02 | -1.3605E-03 | 1.1884E-03 | -1.79E-03 | 1.1943E-03 | -3.9813E-04 | 7.2602E-05 | -6.2472E-06 | 9.9236E-08 |
| 9 | -19.7673 | -2.3222E-02 | -4.2552E-03 | 4.1556E-03 | -4.1497E-03 | 3.1681E-03 | -1.2551E-03 | 2.6674E-04 | -2.9398E-05 | 1.2723E-06 |
| 10 | -53.4289 | 5.8041E-03 | -1.5244E-02 | 1.237E-02 | -8.5904E-03 | 4.8681E-03 | -1.7555E-03 | 3.7817E-04 | -4.5062E-05 | 2.2949E-06 |
| 11 | -3.9913 | 2.3443E-03 | 4.4669E-03 | 1.8047E-04 | -1.9545E-03 | 1.1931E-03 | -3.5311E-04 | 4.9755E-05 | -2.0445E-06 | -1.0943E-07 |
| 12 | 0.1798 | -7.1329E-03 | 2.1505E-02 | -1.2973E-02 | 4.6133E-03 | -7.3683E-04 | -3.5988E-05 | 2.8308E-05 | -3.1459E-06 | 8.6335E-08 |
| 13 | 99 | -1.6823E-02 | 1.0178E-02 | -8.1197E-03 | 3.4287E-03 | -8.8133E-04 | 1.7685E-04 | -3.3986E-05 | 4.8382E-06 | -3.0348E-07 |
| 14 | 71.4237 | -5.2215E-03 | -1.0281E-02 | 5.9813E-03 | -2.7498E-03 | 8.5767E-04 | -1.6025E-04 | 1.5827E-05 | -5.9399E-07 | -4.2245E-09 |
| 15 | -97.0727 | 3.1656E-03 | -1.4047E-02 | 5.8546E-03 | -1.7971E-03 | 3.3257E-04 | -2.3721E-05 | -2.4773E-06 | 5.5151E-07 | -2.6999E-08 |
| 16 | 31.2214 | 1.7426E-02 | -1.6493E-02 | 6.1922E-03 | -1.5392E-03 | 2.6573E-04 | -3.1767E-05 | 2.4876E-06 | -1.1261E-07 | 2.1984E-09 |
| 17 | 1.4375 | 3.7372E-02 | -2.8012E-02 | 5.5739E-03 | 1.7563E-04 | -2.4922E-04 | 4.4035E-05 | -3.7292E-06 | 1.6029E-07 | -2.8128E-09 |
| 18 | 0.9652 | 4.5608E-02 | -2.6168E-02 | 5.7351E-03 | -4.8785E-04 | -1.9957E-05 | 7.9337E-06 | -7.0038E-07 | 2.8008E-08 | -4.3677E-10 |
| 19 | -2.1014 | 1.8466E-02 | -6.1072E-03 | 9.0066E-04 | -5.7506E-05 | 5.4924E-07 | 1.4136E-07 | -8.6874E-09 | 2.1328E-10 | -1.9879E-12 |
| 20 | 11.3038 | -5.6616E-03 | 5.8111E-04 | -6.5421E-05 | 7.8941E-07 | 4.8574E-07 | -4.2601E-08 | 1.567E-09 | -2.7209E-11 | 1.8062E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.37 | mm | 0.13 | printed | table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 7.26 mm and the patent prints 7.37. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.620, 1.666, 1.678), taken from the printed focal lengths of the single lenses, it is 7.372 mm.
- Real rays at 60 % of the aperture meet within 17 micrometers up to 85 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
