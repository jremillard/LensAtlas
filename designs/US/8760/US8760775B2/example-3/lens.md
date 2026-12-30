# Miniature camera lens, 5 elements, 3.74 mm, f/2.77

- lens: US8760775B2/example-3
- source: US8760775B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm
at f/2.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.77 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1695 | 0.4492 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 21.4195 | 0.0999 | air | asphere |
| 3 | -2.2911 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -52.9388 | 0.1007 | air | asphere |
| 5 | 2.1815 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 6.4423 | 0.6867 | air | asphere |
| 7 | -368.9389 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 0.9379 | 0.0999 | air | asphere |
| 9 | 1.1692 | 0.4252 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 2.7879 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.269072 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36447 | -1.31527E-01 | 2.285851E+00 | -4.106738E+00 | -2.798496E+00 | 1.418761E+01 | 4.522155E+01 | -2.365892E+02 | 2.723618E+02 | 1.486213E+02 | -2.95187E+02 | -5.017329E+02 | 9.617297E+02 | -3.264623E+02 | -9.070377E+01 |
| 2 | -59.62706 | -4.802376E-02 | 7.282633E-02 | -3.638545E-01 | -5.087103E+00 | 3.421854E+01 | -9.059042E+01 | 1.235046E+02 | -9.584214E+01 | -7.502028E+01 | 7.043104E+02 | -1.643416E+03 | 1.784396E+03 | -8.792943E+02 | 1.387725E+02 |
| 3 | -96.65287 | 9.566805E-02 | -1.882584E+00 | 3.615102E+00 | 5.027546E+00 | -2.423555E+01 | 2.309367E+01 | 4.935846E+00 | 1.048989E+01 | -4.428419E+01 | -6.288409E+01 | 2.181675E+02 | -1.641527E+02 | 1.515501E+01 | 1.673175E+01 |
| 4 | 5.802951 | 1.593638E-02 | -6.590977E-01 | 8.676877E-01 | 3.125693E+00 | -4.950269E+00 | -1.211629E+00 | 4.111547E+00 | -1.504428E-01 | 1.005233E+01 | -1.659592E+01 | -5.24831E+00 | 2.3691E+01 | -1.623323E+01 | 2.957348E+00 |
| 5 | -101 | -1.81342E-02 | 6.527152E-01 | -4.330711E+00 | 1.031798E+01 | -1.154967E+01 | 1.736588E+00 | 1.431842E+01 | -1.334381E+01 | -5.631732E+00 | -1.830514E+01 | 7.889286E+01 | -6.012395E+01 | -8.206386E+00 | 1.571963E+01 |
| 6 | -3.124792 | -1.39266E-03 | -2.330786E-01 | -9.964732E-01 | 3.965864E+00 | -9.577997E+00 | 1.594152E+01 | 8.785592E+00 | -1.22328E+02 | 2.791393E+02 | -2.987356E+02 | 1.464879E+02 | -1.497468E+01 | -7.247687E+00 | -2.001708E-01 |
| 7 | -100.5514 | -2.576782E-01 | 3.549791E+00 | -4.249244E+01 | 2.415782E+02 | -8.370678E+02 | 1.82084E+03 | -2.329429E+03 | 1.140105E+03 | 1.269588E+03 | -2.507498E+03 | 1.569626E+03 | -1.897059E+02 | -2.131013E+02 | 7.334977E+01 |
| 8 | -12.15105 | -5.30006E-01 | -1.329349E-02 | 2.44357E-01 | 3.920565E-01 | -1.949682E+00 | 1.889897E+00 | 6.173665E-02 | -3.713736E-01 | -6.162899E-01 | 4.782597E-01 | 9.366505E-02 | -1.152005E-01 | 3.141877E-04 | 7.593481E-03 |
| 9 | -35.42863 | -3.48099E-02 | -1.029706E+00 | 3.043679E-01 | 1.345378E+00 | -3.580015E-01 | -1.186126E+00 | 6.637075E-01 | 2.324728E-01 | -2.119073E-01 | -7.833306E-03 | 1.765755E-02 | 1.046314E-02 | -6.747899E-03 | 9.602326E-04 |
| 10 | -4.350689 | 8.867505E-02 | -1.347263E+00 | 2.204982E+00 | -1.819726E+00 | 1.726757E+00 | -1.768269E+00 | 5.367839E-01 | 8.26057E-01 | -8.747282E-01 | 2.818861E-01 | 1.875721E-02 | -3.392796E-02 | 7.613571E-03 | -5.126563E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2691 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
