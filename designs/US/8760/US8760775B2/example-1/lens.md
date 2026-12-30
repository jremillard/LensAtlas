# Miniature camera lens, 5 elements, 3.72 mm, f/2.79

- lens: US8760775B2/example-1
- source: US8760775B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.72 mm
at f/2.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1916 | 0.4262 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 10.0326 | 0.1287 | air | asphere |
| 3 | -2.3603 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -42.8398 | 0.0999 | air | asphere |
| 5 | 1.9172 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 4.5163 | 0.7136 | air | asphere |
| 7 | 5.9361 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 1.2836 | 0.1 | air | asphere |
| 9 | 1.7604 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.9466 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.274603 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36459 | -1.742944E-01 | 2.375746E+00 | -3.137401E+00 | -1.484031E+01 | 7.412212E+01 | -1.21076E+02 | 2.786421E+01 | 8.802861E+01 | 3.089445E+00 | 1.538738E+02 | -7.387355E+02 | 5.227366E+02 | 3.886375E+02 | -4.019144E+02 |
| 2 | -59.62706 | -1.235195E-01 | 4.766374E-01 | 1.657003E-01 | -1.394453E+01 | 5.729906E+01 | -9.045202E+01 | 1.272073E+01 | 1.016182E+02 | -3.406681E+01 | -5.700989E+01 | -5.119646E+01 | -1.021273E+01 | 2.546035E+02 | -1.772008E+02 |
| 3 | -96.65387 | 1.675156E-01 | -2.014356E+00 | 2.734886E+00 | 1.36871E+01 | -4.149934E+01 | -6.684536E+01 | 6.141178E+02 | -1.584343E+03 | 2.076281E+03 | -9.710206E+02 | -1.305335E+03 | 2.635299E+03 | -1.890515E+03 | 5.197787E+02 |
| 4 | 5.802959 | 7.138747E-02 | -9.746571E-01 | 1.319744E+00 | 6.000803E+00 | -1.870282E+01 | 1.645361E+01 | 4.401971E+00 | 1.015102E+01 | -6.477797E+01 | 5.195051E+01 | 5.179783E+00 | 4.296229E+01 | -1.006696E+02 | 4.656333E+01 |
| 5 | -101 | -1.450761E-02 | 1.182768E+00 | -5.184698E+00 | 5.320197E+00 | 1.074348E+01 | -3.842348E+01 | 5.910951E+01 | -6.358512E+01 | 6.204387E+01 | -1.063402E+02 | 2.003205E+02 | -2.091364E+02 | 1.012719E+02 | -1.72451E+01 |
| 6 | -3.124903 | 2.353303E-02 | -4.332807E-01 | -2.298966E-02 | 4.034791E-01 | 1.613984E+00 | -4.487961E+00 | -1.245958E+00 | 1.303564E+01 | -8.387129E+00 | -8.278668E+00 | 6.826757E+00 | 4.176736E+00 | -3.194596E+00 | -8.635598E-02 |
| 7 | -100.5514 | -2.327602E-01 | 8.57106E-01 | -3.70843E+00 | 3.489211E+00 | 9.171945E+00 | -2.068029E+01 | -7.00372E+00 | 4.248842E+01 | -2.221943E+01 | 1.63163E-01 | -2.965275E+01 | 3.865015E+01 | -1.038228E+01 | -1.564753E+00 |
| 8 | -12.1465 | -7.535719E-01 | 4.389932E-01 | 7.222134E-02 | -6.278086E-01 | 8.646616E-01 | -1.761564E-01 | -2.109263E+00 | 4.143717E+00 | -3.285049E+00 | 8.914058E-01 | 3.747649E-01 | -3.660854E-01 | 1.109534E-01 | -1.258762E-02 |
| 9 | -35.43509 | -5.508807E-01 | -9.48217E-01 | 1.276275E+00 | 1.111641E+00 | -1.540432E+00 | -9.537622E-02 | 3.806414E-01 | 1.710542E-01 | -1.145447E-01 | -1.074698E-01 | 8.710937E-02 | -1.647467E-02 | -1.358908E-03 | 5.198454E-04 |
| 10 | -4.360501 | -1.611343E-01 | -1.031611E+00 | 1.725343E+00 | -5.492365E-01 | -1.197511E-02 | -9.577544E-01 | 1.251834E+00 | -5.077458E-01 | 6.089544E-03 | 2.743957E-02 | 7.206732E-03 | -3.529036E-03 | -5.586527E-04 | 2.250793E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2746 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
