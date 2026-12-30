# Wide-angle phone lens, 6 elements

- lens: US11119297B2/embodiment-3
- source: US11119297B2
- example: Embodiment 3, tables 5 and 6 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 39.85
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
- Half field: 39.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.587 | 0.3 | 1.5441 / 56.0 | asphere |
| 2 | 1.399 | 0.05 | air | stop, asphere |
| 3 | 1.30853 | 0.56 | 1.5441 / 56.0 | asphere |
| 4 | 65.037 | 0.03 | air | asphere |
| 5 | 37.064 | 0.18 | 1.67 / 19.4 | asphere |
| 6 | 3.608 | 0.27 | air | asphere |
| 7 | -45.389 | 0.45 | 1.615 / 25.6 | asphere |
| 8 | -13.004 | 0.5 | air | asphere |
| 9 | 5.18 | 0.47 | 1.5441 / 56.0 | asphere |
| 10 | -6.944 | 0.26 | air | asphere |
| 11 | -61.752 | 0.44 | 1.535 / 56.0 | asphere |
| 12 | 1.513 | 0.12 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | cover glass |
| 14 | infinity | 0.62 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.79652 | -1.07981E-02 | -1.96335E-01 | 1.076E+00 | -3.72314E+00 | 7.6819E+00 | -9.92438E+00 | 7.82856E+00 | -3.41047E+00 | 6.20318E-01 |
| 2 | 0 | -3.26575E-01 | -4.89791E-02 | 4.85873E-01 | -3.77851E-01 | -1.98963E+00 | 6.28296E+00 | -7.69836E+00 | 4.35218E+00 | -9.32099E-01 |
| 3 | 0 | -2.17246E-01 | -2.137E-02 | 3.22274E-01 | -1.4909E-01 | -1.0565E+00 | 2.96397E+00 | -3.28137E+00 | 1.60863E+00 | -2.76525E-01 |
| 4 | 0 | -2.14879E-01 | 9.01213E-01 | -2.20452E+00 | 3.15463E+00 | -4.77338E+00 | 1.0648E+01 | -1.51342E+01 | 1.01179E+01 | -2.49983E+00 |
| 5 | 0 | -2.51439E-01 | 1.51716E+00 | -5.36002E+00 | 1.61944E+01 | -4.21533E+01 | 7.99193E+01 | -9.40941E+01 | 6.01542E+01 | -1.59386E+01 |
| 6 | 14.56596 | -1.24378E-01 | 7.78387E-01 | -2.92131E+00 | 9.61874E+00 | -2.45341E+01 | 4.14487E+01 | -4.13871E+01 | 2.1285E+01 | -4.16475E+00 |
| 7 | 0 | -2.22957E-01 | 5.70184E-01 | -3.58675E+00 | 1.63154E+01 | -4.88352E+01 | 9.43734E+01 | -1.12938E+02 | 7.63214E+01 | -2.23088E+01 |
| 8 | 0 | -1.7898E-01 | 1.17567E-01 | -1.68238E-01 | -1.85072E-03 | 8.03814E-01 | -1.7135E+00 | 1.72659E+00 | -8.48851E-01 | 1.60073E-01 |
| 9 | -98.94196 | 4.91232E-02 | -2.30313E-01 | 3.46591E-01 | -5.55456E-01 | 5.71209E-01 | -4.07881E-01 | 1.95421E-01 | -5.2494E-02 | 5.75505E-03 |
| 10 | 3.46665 | -1.4574E-02 | 6.23631E-02 | -2.95275E-02 | -7.74489E-02 | 8.49048E-02 | -3.5544E-02 | 7.24808E-03 | -6.84291E-04 | 2.05883E-05 |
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
- Misprints: A8 of surface 2 is printed as -6.28296 and read as 6.28296; A11 of surface 7 is printed
  as 22.3088 and read as -22.3088; A5 of surface 10 is printed as 0.0295275 and read as -0.0295275.
  The other embodiments of the patent have these signs and sizes, and only with them the rays of the
  axis meet (within about 0.03 mm in the inner 80 % of the pupil, as in embodiment 1).
- The table was read by an AI from the text of the patent and traced before it was taken.
