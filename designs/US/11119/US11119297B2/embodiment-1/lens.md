# Wide-angle phone lens, 6 elements

- lens: US11119297B2/embodiment-1
- source: US11119297B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 39.8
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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.588 | 0.31 | 1.5441 / 56.0 | asphere |
| 2 | 1.474 | 0.05 | air | stop, asphere |
| 3 | 1.36381 | 0.54 | 1.5441 / 56.0 | asphere |
| 4 | 48.067 | 0.03 | air | asphere |
| 5 | 32.12 | 0.18 | 1.67 / 19.4 | asphere |
| 6 | 3.591 | 0.27 | air | asphere |
| 7 | -33.39 | 0.45 | 1.615 / 25.6 | asphere |
| 8 | -12.028 | 0.49 | air | asphere |
| 9 | 5.243 | 0.48 | 1.5441 / 56.0 | asphere |
| 10 | -7.038 | 0.26 | air | asphere |
| 11 | -67.116 | 0.44 | 1.535 / 56.0 | asphere |
| 12 | 1.515 | 0.12 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 | cover glass |
| 14 | infinity | 0.62 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.68354 | -9.13521E-03 | -1.9778E-01 | 1.07399E+00 | -3.7246E+00 | 7.68435E+00 | -9.92438E+00 | 7.82856E+00 | -3.41047E+00 | 6.20318E-01 |
| 2 | 0 | -3.17792E-01 | -4.50981E-02 | 4.87311E-01 | -3.76177E-01 | -1.98924E+00 | 6.28296E+00 | -7.69836E+00 | 4.35218E+00 | -9.32099E-01 |
| 3 | 0 | -2.15425E-01 | -1.46858E-02 | 3.30265E-01 | -1.46459E-01 | -1.06205E+00 | 2.96397E+00 | -3.28137E+00 | 1.60863E+00 | -2.76525E-01 |
| 4 | 0 | -2.16036E-01 | 8.98612E-01 | -2.2061E+00 | 3.15587E+00 | -4.77338E+00 | 1.0648E+01 | -1.51342E+01 | 1.01179E+01 | -2.49983E+00 |
| 5 | 0 | -2.48089E-01 | 1.50231E+00 | -5.41516E+00 | 1.68057E+01 | -4.49012E+01 | 8.68011E+01 | -1.03857E+02 | 6.75207E+01 | -1.82367E+01 |
| 6 | 14.60859 | -1.19843E-01 | 7.58465E-01 | -2.90832E+00 | 9.67324E+00 | -2.49666E+01 | 4.28546E+01 | -4.36453E+01 | 2.30552E+01 | -4.7039E+00 |
| 7 | 0 | -2.20098E-01 | 5.6457E-01 | -3.58718E+00 | 1.63124E+01 | -4.88352E+01 | 9.43734E+01 | -1.12938E+02 | 7.63214E+01 | -2.23088E+01 |
| 8 | 0 | -1.78193E-01 | 1.21644E-01 | -1.94686E-01 | 7.7917E-02 | 6.4784E-01 | -1.52068E+00 | 1.582E+00 | -7.90233E-01 | 1.50387E-01 |
| 9 | -98.94196 | 4.40452E-02 | -2.23269E-01 | 3.30763E-01 | -5.16911E-01 | 5.11983E-01 | -3.51448E-01 | 1.64852E-01 | -4.40367E-02 | 4.82839E-03 |
| 10 | 3.46665 | -1.66498E-02 | 5.69143E-02 | -1.52856E-02 | -9.31397E-02 | 9.68355E-02 | -4.1639E-02 | 9.13107E-03 | -9.96671E-04 | 4.18835E-05 |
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
- The table was read by an AI from the text of the patent and traced before it was taken.
