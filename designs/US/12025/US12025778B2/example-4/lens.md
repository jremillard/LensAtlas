# Miniature camera lens, 7 elements, 4.285 mm, f/1.69

- lens: US12025778B2/example-4
- source: US12025778B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.285
- f_number: 1.69
- half_field_deg: 39.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.285 mm at f/1.69, with a
half field of 39.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7749 | 0.6614 | 1.544 / 56.11 | element 1, asphere |
| 2 | 5.4674 | 0.0638 | air | asphere |
| 3 | 3.0715 | 0.1699 | 1.661 / 20.35 | element 2, asphere |
| 4 | 2.0051 | 0.1569 | air | asphere |
| 5 | 2.843 | 0.3189 | 1.544 / 56.11 | element 3, asphere |
| 6 | 6.8926 | 0.4019 | air | asphere |
| 7 | -10.4787 | 0.2975 | 1.544 / 56.11 | element 4, asphere |
| 8 | -5.8824 | 0.1698 | air | asphere |
| 9 | -3.5607 | 0.2493 | 1.65 / 21.52 | element 5, asphere |
| 10 | -10.3932 | 0.1725 | air | asphere |
| 11 | 3.5661 | 0.6381 | 1.639 / 23.52 | element 6, asphere |
| 12 | 4.2393 | 0.1897 | air | asphere |
| 13 | 1.895 | 0.6222 | 1.534 / 55.66 | element 7, asphere |
| 14 | 1.5091 | 0.2664 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.05959662 | -5.388128E-03 | 1.360759E-02 | -5.143389E-02 | 8.478375E-02 | -9.091267E-02 | 5.809972E-02 | -2.160555E-02 |
| 2 | -14.17538 | -4.306502E-02 | 9.288308E-02 | -2.325622E-01 | 3.534198E-01 | -3.510032E-01 | 2.132389E-01 | -7.148945E-02 |
| 3 | -15.52685 | -8.663062E-02 | 1.605935E-01 | -3.452469E-01 | 5.907441E-01 | -6.559703E-01 | 4.479719E-01 | -1.672602E-01 |
| 4 | -3.949547 | -8.211001E-02 | 1.383647E-01 | -2.641935E-01 | 4.599045E-01 | -5.076743E-01 | 3.237747E-01 | -8.923737E-02 |
| 5 | 2.223813 | -4.707033E-02 | 3.782876E-02 | -2.255185E-01 | 5.291208E-01 | -7.300271E-01 | 6.097782E-01 | -2.587448E-01 |
| 6 | 10.17907 | -1.144238E-02 | -2.988196E-02 | 7.285914E-02 | -2.239369E-01 | 3.867412E-01 | -3.403894E-01 | 1.582813E-01 |
| 7 | 82.82273 | -7.058935E-02 | 1.455709E-01 | -8.025071E-01 | 1.95555E+00 | -2.930747E+00 | 2.664231E+00 | -1.328059E+00 |
| 8 | 20.77555 | -4.683581E-02 | 3.236939E-01 | -1.407217E+00 | 3.032509E+00 | -3.988372E+00 | 3.151408E+00 | -1.358967E+00 |
| 9 | -2.86404 | 3.741685E-03 | 3.250115E-02 | -3.738043E-01 | 9.384328E-01 | -1.290963E+00 | 9.983598E-01 | -4.024315E-01 |
| 10 | 38.62747 | 1.299731E-02 | -3.772109E-01 | 7.125089E-01 | -7.442798E-01 | 4.665404E-01 | -1.693862E-01 | 3.26493E-02 |
| 11 | -26.38186 | 1.205689E-01 | -4.049356E-01 | 5.527146E-01 | -5.26659E-01 | 3.282138E-01 | -1.282097E-01 | 2.804537E-02 |
| 12 | -40.61633 | 7.34504E-03 | -2.956014E-02 | 8.087935E-03 | 4.022267E-04 | -1.143148E-03 | 3.729914E-04 | -5.312028E-05 |
| 13 | -0.9242441 | -3.564973E-01 | 1.50176E-01 | -3.346026E-02 | 4.075485E-03 | -2.106308E-04 | -6.300106E-06 | 1.245585E-06 |
| 14 | -0.9893056 | -2.639672E-01 | 1.227534E-01 | -4.522021E-02 | 1.15704E-02 | -1.886107E-03 | 1.848884E-04 | -9.910713E-06 |

| surface | A18 |
|---|---|
| 1 | 3.359683E-03 |
| 2 | 1.0070979E-02 |
| 3 | 2.5994699E-02 |
| 4 | 2.865033E-03 |
| 5 | 4.3055003E-02 |
| 6 | -2.7352427E-02 |
| 7 | 2.78695839E-01 |
| 8 | 2.45214958E-01 |
| 9 | 6.5180072E-02 |
| 10 | -2.582809E-03 |
| 11 | -2.569597E-03 |
| 12 | 2.946E-06 |
| 13 | -4.1E-08 |
| 14 | 2.23E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.285 | mm | 0.0171 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
