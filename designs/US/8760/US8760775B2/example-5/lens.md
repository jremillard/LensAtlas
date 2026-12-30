# Miniature camera lens, 5 elements, 3.73 mm, f/2.78

- lens: US8760775B2/example-5
- source: US8760775B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.78
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm
at f/2.78.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.78 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2043 | 0.4383 | 1.533914 / 55.89 | element 1, asphere |
| 2 | -362.1279 | 0.1 | air | asphere |
| 3 | -2.4172 | 0.3499 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -61.6446 | 0.1217 | air | asphere |
| 5 | 2.7580 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 6.8268 | 0.6794 | air | asphere |
| 7 | 5.2657 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 0.9379 | 0.0999 | air | asphere |
| 9 | 1.2241 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.9452 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.28455 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36387 | -1.431379E-01 | 2.181283E+00 | -3.134828E+00 | -1.183136E+01 | 6.655814E+01 | -1.404484E+02 | 1.787941E+02 | -2.740186E+02 | 3.041017E+02 | 6.868786E+02 | -2.680284E+03 | 3.178536E+03 | -1.453945E+03 | 1.316676E+02 |
| 2 | -59.62706 | -6.676352E-02 | 2.855559E-01 | -9.316515E-01 | -4.025538E+00 | 2.631117E+01 | -4.279578E+01 | -1.739833E+01 | 8.188639E+01 | 5.417156E+01 | -1.895847E+02 | -3.397825E+01 | 2.147744E+02 | -2.783435E+01 | -6.626603E+01 |
| 3 | -96.65231 | 1.86611E-01 | -2.159879E+00 | 4.360765E+00 | 4.75455E+00 | -2.560067E+01 | 1.344066E+01 | 4.198485E+01 | -5.716425E+00 | -1.02653E+02 | -8.094709E+01 | 4.822607E+02 | -4.817941E+02 | 1.439982E+02 | 7.887787E+00 |
| 4 | 5.802951 | 5.089565E-02 | -5.641846E-01 | 1.01958E+00 | 2.208244E+00 | -6.318067E+00 | 4.520063E+00 | 2.994437E+00 | -2.962509E+00 | -7.539691E+00 | 6.986635E+00 | 1.522812E+01 | -2.023425E+01 | -6.10861E-01 | 5.135883E+00 |
| 5 | -101 | -6.015433E-02 | 2.023028E-01 | 1.025777E+00 | -2.231635E+01 | 1.138186E+02 | -2.808933E+02 | 2.701973E+02 | 3.657568E+02 | -1.436068E+03 | 1.755206E+03 | -8.000804E+02 | -2.167209E+02 | 3.405287E+02 | -9.049537E+01 |
| 6 | -3.121441 | 1.605217E-02 | -3.773076E-01 | -1.605296E-01 | 8.545475E-01 | -1.77172E+00 | 7.585217E+00 | -1.609861E+01 | 2.600485E+00 | 3.581661E+01 | -4.304036E+01 | 3.912932E+00 | 1.642474E+01 | -3.756232E+00 | -1.999222E+00 |
| 7 | -100.5514 | -1.633596E-01 | 2.859654E-01 | -2.401622E+00 | 2.809302E+00 | 6.791903E+00 | -2.344662E+01 | 2.233047E+01 | -1.140851E+01 | 2.129923E+01 | -2.486716E+01 | -4.873629E+00 | 2.055179E+01 | -7.657335E+00 | -1.544427E-01 |
| 8 | -12.17915 | -4.706311E-01 | 2.574317E-01 | -5.322338E-01 | 7.023893E-01 | -1.648062E+00 | 2.850588E+00 | -2.364646E+00 | 1.020612E+00 | -6.390493E-01 | 7.446534E-01 | -4.810698E-01 | 1.575336E-01 | -3.337434E-02 | 5.040902E-03 |
| 9 | -35.4165 | 1.181103E-02 | -1.265861E+00 | -4.566393E-01 | 3.701953E+00 | -2.713858E+00 | 2.294602E-01 | -1.714414E-01 | 5.81688E-01 | -2.255137E-01 | 4.903667E-02 | -1.278817E-01 | 1.049249E-01 | -3.267115E-02 | 3.630711E-03 |
| 10 | -4.35057 | 7.911942E-02 | -1.48758E+00 | 1.32322E+00 | 1.552784E+00 | -2.942521E+00 | 1.380548E+00 | -1.262518E-02 | -4.775333E-02 | -6.061421E-02 | 1.666021E-03 | 1.385286E-02 | 2.314263E-03 | -3.542479E-03 | 6.272792E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2845 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
