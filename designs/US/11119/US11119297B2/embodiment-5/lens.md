# Wide-angle phone lens, 6 elements

- lens: US11119297B2/embodiment-5
- source: US11119297B2
- example: Embodiment 5, tables 9 and 10 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 39.7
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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7 | 0.31 | 1.5441 / 56.0 | asphere |
| 2 | 1.597 | 0.05 | air | stop, asphere |
| 3 | 1.39372 | 0.61 | 1.5441 / 56.0 | asphere |
| 4 | 25.603 | 0.03 | air | asphere |
| 5 | 37.579 | 0.18 | 1.67 / 19.4 | asphere |
| 6 | 3.812 | 0.3 | air | asphere |
| 7 | -26.062 | 0.37 | 1.615 / 25.6 | asphere |
| 8 | -8.724 | 0.54 | air | asphere |
| 9 | 4.893 | 0.42 | 1.5441 / 56.0 | asphere |
| 10 | -10.759 | 0.27 | air | asphere |
| 11 | -46.006 | 0.46 | 1.535 / 56.0 | asphere |
| 12 | 1.559 | 0.12 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | cover glass |
| 14 | infinity | 0.6 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.03589 | -1.37133E-02 | -2.37496E-01 | 1.06713E+00 | -3.70266E+00 | 7.68431E+00 | -9.93971E+00 | 7.87367E+00 | -3.44183E+00 | 6.23494E-01 |
| 2 | 0 | -4.32243E-01 | -5.33905E-02 | 5.40231E-01 | -4.50624E-01 | -2.10185E+00 | 6.40793E+00 | -7.64188E+00 | 4.28553E+00 | -9.26578E-01 |
| 3 | 0 | -2.87027E-01 | -4.76421E-02 | 4.57724E-01 | -2.33988E-01 | -1.25425E+00 | 3.04467E+00 | -3.10093E+00 | 1.49582E+00 | -2.76525E-01 |
| 4 | 0 | -2.03063E-01 | 8.93347E-01 | -2.29959E+00 | 3.51444E+00 | -5.42973E+00 | 1.11614E+01 | -1.52829E+01 | 1.01179E+01 | -2.49983E+00 |
| 5 | 0 | -2.64154E-01 | 1.56852E+00 | -6.49883E+00 | 2.33667E+01 | -6.71311E+01 | 1.32504E+02 | -1.60612E+02 | 1.06746E+02 | -2.9801E+01 |
| 6 | 16.17202 | -1.36509E-01 | 8.40278E-01 | -4.01112E+00 | 1.57907E+01 | -4.42952E+01 | 7.98781E+01 | -8.63582E+01 | 5.03387E+01 | -1.20522E+01 |
| 7 | 0 | -2.36152E-01 | 5.3733E-01 | -3.5769E+00 | 1.62552E+01 | -4.88352E+01 | 9.43734E+01 | -1.12938E+02 | 7.63214E+01 | -2.23088E+01 |
| 8 | 0 | -1.91781E-01 | 9.48082E-02 | -9.16749E-02 | -2.38181E-01 | 1.16608E+00 | -2.01229E+00 | 1.8205E+00 | -8.20447E-01 | 1.43203E-01 |
| 9 | -98.94196 | 4.54537E-02 | -1.71543E-01 | 1.48193E-01 | -1.89075E-01 | 1.57498E-01 | -1.15351E-01 | 6.71319E-02 | -2.06937E-02 | 2.40223E-03 |
| 10 | 3.46665 | -4.79937E-02 | 1.31097E-01 | -1.65485E-01 | 8.45476E-02 | -3.75374E-02 | 2.19717E-02 | -8.77257E-03 | 1.72322E-03 | -1.29179E-04 |
| 11 | 69.15039 | -5.3794E-01 | 6.06574E-01 | -3.98044E-01 | 1.69045E-01 | -4.61958E-02 | 7.90422E-03 | -7.96325E-04 | 4.08709E-05 | -7.02266E-07 |
| 12 | -11.69187 | -2.04884E-01 | 1.84566E-01 | -1.14571E-01 | 4.72572E-02 | -1.27448E-02 | 2.16744E-03 | -2.19818E-04 | 1.19407E-05 | -2.62036E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The order of the aspheric terms is A3, A4, A5 and so on; the odd terms use the distance from the
  axis, which is never negative.
- The stop is printed as "STOP" at surface 2.
- Misprints: A3 of surface 1 is printed as 0.0137133 and read as -0.0137133; A4 of surface 2 is
  printed as 0.0533905 and read as -0.0533905; A4 of surface 3 is printed as 0.0476421 and read as
  -0.0476421. The other embodiments of the patent have these signs and sizes, and only with them the
  rays of the axis meet (within about 0.03 mm in the inner 80 % of the pupil, as in embodiment 1).
- The table was read by an AI from the text of the patent and traced before it was taken.
