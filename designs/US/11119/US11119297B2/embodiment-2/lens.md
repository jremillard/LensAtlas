# Wide-angle phone lens, 6 elements

- lens: US11119297B2/embodiment-2
- source: US11119297B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 39.95
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Sekonix for the camera of a thin phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.609 | 0.28 | 1.5441 / 56.0 | asphere |
| 2 | 1.308 | 0.05 | air | stop, asphere |
| 3 | 1.22801 | 0.58 | 1.5441 / 56.0 | asphere |
| 4 | -335.675 | 0.03 | air | asphere |
| 5 | 49.121 | 0.18 | 1.67 / 19.4 | asphere |
| 6 | 3.529 | 0.27 | air | asphere |
| 7 | -53.452 | 0.44 | 1.615 / 25.6 | asphere |
| 8 | -11.885 | 0.51 | air | asphere |
| 9 | 4.885 | 0.47 | 1.5441 / 56.0 | asphere |
| 10 | -7.727 | 0.26 | air | asphere |
| 11 | -61.599 | 0.44 | 1.535 / 56.0 | asphere |
| 12 | 1.513 | 0.12 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | cover glass |
| 14 | infinity | 0.62 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.15805 | -1.51749E-02 | -1.94361E-01 | 1.0736E+00 | -3.7178E+00 | 7.67994E+00 | -9.92438E+00 | 7.82856E+00 | -3.41047E+00 | 6.20318E-01 |
| 2 | 0 | -3.5352E-01 | -5.63356E-02 | 4.87539E-01 | -3.88104E-01 | -1.98333E+00 | 6.28296E+00 | -7.69836E+00 | 4.35218E+00 | -9.32099E-01 |
| 3 | 0 | -2.25727E-01 | -2.80544E-02 | 3.0007E-01 | -1.48516E-01 | -1.04961E+00 | 2.96397E+00 | -3.28137E+00 | 1.60863E+00 | -2.76525E-01 |
| 4 | 0 | -2.06471E-01 | 9.09641E-01 | -2.20451E+00 | 3.14793E+00 | -4.77338E+00 | 1.0648E+01 | -1.51342E+01 | 1.01179E+01 | -2.49983E+00 |
| 5 | 0 | -2.70484E-01 | 1.57893E+00 | -5.47756E+00 | 1.64092E+01 | -4.19708E+01 | 7.81735E+01 | -9.0861E+01 | 5.75249E+01 | -1.51231E+01 |
| 6 | 13.4496 | -1.51661E-01 | 8.70042E-01 | -3.21826E+00 | 1.04668E+01 | -2.56356E+01 | 4.11225E+01 | -3.87932E+01 | 1.86039E+01 | -3.26426E+00 |
| 7 | 0 | -2.3496E-01 | 5.87048E-01 | -3.61422E+00 | 1.63489E+01 | -4.88352E+01 | 9.43734E+01 | -1.12938E+02 | 7.63214E+01 | -2.23088E+01 |
| 8 | 0 | -1.85547E-01 | 1.1109E-01 | -9.46649E-02 | -3.06289E-01 | 1.5375E+00 | -2.77312E+00 | 2.62816E+00 | -1.25691E+00 | 2.34192E-01 |
| 9 | -98.94196 | 6.45298E-02 | -2.56208E-01 | 3.63679E-01 | -5.28472E-01 | 4.90023E-01 | -3.10042E-01 | 1.31215E-01 | -3.07716E-02 | 2.80924E-03 |
| 10 | 3.46665 | -1.51797E-02 | 7.2752E-02 | -6.05708E-02 | -3.74154E-02 | 5.76028E-02 | -2.51923E-02 | 5.08341E-03 | -4.55392E-04 | 1.13808E-05 |
| 11 | 69.15039 | -5.3794E-01 | 6.06574E-01 | -3.98044E-01 | 1.69045E-01 | -4.61958E-02 | 7.90422E-03 | -7.96325E-04 | 4.08709E-05 | -7.02266E-07 |
| 12 | -11.69187 | -2.04884E-01 | 1.84566E-01 | -1.14571E-01 | 4.72572E-02 | -1.27448E-02 | 2.16744E-03 | -2.19818E-04 | 1.19407E-05 | -2.62036E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.62 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The order of the aspheric terms is A3, A4, A5 and so on; the odd terms use the distance from the
  axis, which is never negative.
- The stop is printed as "STOP" at surface 2.
- Misprints: A5 of surface 3 is printed as 3.0007 and read as 0.30007. The other embodiments of the
  patent have these signs and sizes, and only with them the rays of the axis meet (within about 0.03
  mm in the inner 80 % of the pupil, as in embodiment 1).
- The table was read by an AI from the text of the patent and traced before it was taken.
