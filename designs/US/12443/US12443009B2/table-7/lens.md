# Miniature camera lens, 8 elements, 7.35 mm

- lens: US12443009B2/table-7
- source: US12443009B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.35 mm, with a half field
of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.566 | 0.819 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.782 | 0.025 | air | asphere |
| 3 | 4.841 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.279 | 0.189 | air | asphere |
| 5 | 5.265 | 0.533 | 1.535 / 55.7 | element 3, asphere |
| 6 | 11.819 | 0.248 | air | asphere |
| 7 | 38.407 | 0.25 | 1.567 / 37.4 | element 4, asphere |
| 8 | 62.461 | 0.474 | air | asphere |
| 9 | 190.903 | 0.341 | 1.680 / 18.2 | element 5, asphere |
| 10 | 23.634 | 0.457 | air | asphere |
| 11 | 21.495 | 0.34 | 1.635 / 24.0 | element 6, asphere |
| 12 | 20.020 | 0.553 | air | asphere |
| 13 | 4.815 | 0.474 | 1.567 / 37.4 | element 7, asphere |
| 14 | 10.552 | 1.281 | air | asphere |
| 15 | 10.678 | 0.525 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.276 | 0.229 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.291 | 8.795E-03 | -1.274E-04 | -3.352E-04 | 4.128E-03 | -1.147E-02 | 1.695E-02 | -1.587E-02 | 1.009E-02 | -4.479E-03 | 1.396E-03 | -2.996E-04 | 4.225E-05 | -3.526E-06 | 1.32E-07 |
| 2 | 10.572 | 5.771E-03 | -1.771E-02 | 2.394E-02 | -2.743E-02 | 2.775E-02 | -3.155E-02 | 3.621E-02 | -3.183E-02 | 1.927E-02 | -7.857E-03 | 2.12E-03 | -3.63E-04 | 3.574E-05 | -1.541E-06 |
| 3 | -11.034 | 5.234E-03 | 1.639E-03 | -3.705E-02 | 1.336E-01 | -2.674E-01 | 3.42E-01 | -2.964E-01 | 1.793E-01 | -7.664E-02 | 2.306E-02 | -4.782E-03 | 6.515E-04 | -5.256E-05 | 1.907E-06 |
| 4 | -4.308 | -2.066E-03 | 9.401E-03 | -1.264E-02 | 1.732E-02 | -5.686E-03 | -3.818E-02 | 8.952E-02 | -1.035E-01 | 7.461E-02 | -3.546E-02 | 1.115E-02 | -2.236E-03 | 2.592E-04 | -1.323E-05 |
| 5 | 0.413 | -3.813E-03 | 1.552E-03 | 1.389E-02 | -5.926E-02 | 1.797E-01 | -3.581E-01 | 4.778E-01 | -4.372E-01 | 2.784E-01 | -1.233E-01 | 3.724E-02 | -7.325E-03 | 8.457E-04 | -4.351E-05 |
| 6 | -8.205 | -1.312E-02 | 3.161E-02 | -9.871E-02 | 1.982E-01 | -2.202E-01 | 8.357E-02 | 1.257E-01 | -2.354E-01 | 1.973E-01 | -1.017E-01 | 3.4E-02 | -7.206E-03 | 8.831E-04 | -4.771E-05 |
| 7 | 61.581 | -1.364E-02 | -6.659E-02 | 3.489E-01 | -1.084E+00 | 2.288E+00 | -3.401E+00 | 3.642E+00 | -2.84E+00 | 1.615E+00 | -6.621E-01 | 1.907E-01 | -3.657E-02 | 4.196E-03 | -2.178E-04 |
| 8 | 3.924 | -2.56E-02 | 6.573E-02 | -3.041E-01 | 9.592E-01 | -2.034E+00 | 3.024E+00 | -3.228E+00 | 2.504E+00 | -1.415E+00 | 5.763E-01 | -1.651E-01 | 3.161E-02 | -3.636E-03 | 1.904E-04 |
| 9 | 99 | -6.001E-02 | 1.966E-01 | -1.004E+00 | 3.349E+00 | -7.521E+00 | 1.175E+01 | -1.307E+01 | 1.047E+01 | -6.063E+00 | 2.511E+00 | -7.25E-01 | 1.386E-01 | -1.576E-02 | 8.067E-04 |
| 10 | -1.999 | -5.664E-02 | 1.184E-01 | -3.892E-01 | 8.705E-01 | -1.34E+00 | 1.451E+00 | -1.125E+00 | 6.303E-01 | -2.553E-01 | 7.394E-02 | -1.49E-02 | 1.982E-03 | -1.561E-04 | 5.507E-06 |
| 11 | -88.686 | -6.09E-02 | 5.342E-02 | -4.242E-02 | -7.074E-03 | 6.855E-02 | -9.999E-02 | 8.587E-02 | -5E-02 | 2.054E-02 | -5.989E-03 | 1.215E-03 | -1.633E-04 | 1.307E-05 | -4.706E-07 |
| 12 | -43.159 | -7.805E-02 | 5.856E-02 | -3.305E-02 | -7.269E-03 | 3.478E-02 | -3.604E-02 | 2.205E-02 | -9.044E-03 | 2.578E-03 | -5.129E-04 | 6.988E-05 | -6.211E-06 | 3.244E-07 | -7.546E-09 |
| 13 | 1.176 | -6.886E-02 | 2.108E-02 | -3.59E-03 | -8.798E-03 | 1.054E-02 | -6.495E-03 | 2.604E-03 | -7.221E-04 | 1.412E-04 | -1.942E-05 | 1.84E-06 | -1.142E-07 | 4.181E-09 | -6.851E-11 |
| 14 | 0.33 | -4.072E-02 | 7.607E-03 | 4.796E-03 | -1.005E-02 | 7.698E-03 | -3.607E-03 | 1.148E-03 | -2.574E-04 | 4.118E-05 | -4.673E-06 | 3.674E-07 | -1.901E-08 | 5.815E-10 | -7.961E-12 |
| 15 | -0.054 | -1.342E-01 | 5.571E-02 | -1.735E-02 | 4.013E-03 | -6.718E-04 | 8.183E-05 | -7.332E-06 | 4.859E-07 | -2.373E-08 | 8.423E-10 | -2.11E-11 | 3.536E-13 | -3.551E-15 | 1.616E-17 |
| 16 | -10.582 | -6.145E-02 | 2.26E-02 | -6.075E-03 | 1.166E-03 | -1.588E-04 | 1.539E-05 | -1.056E-06 | 5.012E-08 | -1.529E-09 | 2.294E-11 | 1.829E-13 | -1.53E-14 | 2.71E-16 | -1.735E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.35 | mm | 0.0294 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
