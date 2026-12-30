# Miniature camera lens, 7 elements, 4.807 mm

- lens: US12529868B2/table-17
- source: US12529868B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.807
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.807 mm, with a half field
of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.742 | 0.608 | 1.544 / 56.1 | element 1, asphere |
| 2 | 6.323 | 0.1 | air | asphere |
| 3 | 5.728 | 0.2 | 1.680 / 18.4 | element 2, asphere |
| 4 | 2.746 | 0.031 | air | asphere |
| 5 | 3.196 | 0.355 | 1.535 / 56.1 | element 3, asphere |
| 6 | 6.869 | 0.332 | air | asphere |
| 7 | 24.890 | 0.21 | 1.680 / 18.4 | element 4, asphere |
| 8 | 17.264 | 0.407 | air | asphere |
| 9 | 14.191 | 0.259 | 1.614 / 25.9 | element 5, asphere |
| 10 | 5.641 | 0.267 | air | asphere |
| 11 | 3.893 | 0.34 | 1.567 / 38.0 | element 6, asphere |
| 12 | -19.104 | 0.483 | air | asphere |
| 13 | 18.393 | 0.58 | 1.544 / 56.1 | element 7, asphere |
| 14 | 1.913 | 0.161 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.717 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.392 | 5.302E-02 | -7.942E-03 | -1.729E-03 | -5.372E-04 | 7.368E-05 | -7.417E-05 | 3.809E-05 | -4.762E-05 | 3.315E-05 | -2.729E-05 | 1.76E-05 | -4.51E-06 | -3.123E-07 | 2.261E-07 |
| 2 | 23.221 | -2.581E-02 | -1.104E-02 | 1.58E-04 | -5.97E-04 | 6.114E-05 | -1.529E-04 | 5.854E-05 | -3.58E-05 | 2.039E-05 | -8.078E-06 | 3.563E-06 | -4.624E-06 | 2.822E-06 | -5.768E-07 |
| 3 | -23.029 | 2.925E-02 | -2.014E-03 | 1.028E-03 | 2.359E-04 | -2.014E-04 | 4.658E-05 | -1.965E-05 | 3.084E-05 | -1.205E-05 | 1.77E-06 | -1.968E-07 | 7.937E-07 | -9.78E-07 | 2.768E-07 |
| 4 | -4.698 | 1.901E-02 | 4.148E-03 | -1.156E-04 | -9.511E-04 | 4.637E-05 | 4.221E-05 | 1.292E-04 | -5.206E-05 | 2.067E-05 | -2.094E-05 | 1.254E-05 | -5.789E-06 | 5.448E-07 | 3.287E-07 |
| 5 | 0 | 2.18E-02 | 1.793E-02 | 5.894E-04 | -2.824E-04 | -2.134E-04 | 7.72E-05 | 8.884E-06 | 2.246E-05 | -1.823E-05 | 1.074E-05 | -4.728E-06 | 4.719E-06 | -3.136E-06 | 6.343E-07 |
| 6 | 0 | 3.613E-02 | 1.151E-02 | 1.188E-03 | 4.936E-04 | -6.169E-05 | 8.482E-05 | -5.462E-05 | 4.319E-05 | -2.242E-05 | 1.237E-05 | -1.168E-05 | 4.219E-06 | -3.034E-07 | 2.05E-07 |
| 7 | 0 | -1.284E-01 | -8.042E-03 | -1.888E-03 | -3.182E-03 | -2.073E-03 | -1.872E-03 | -9.711E-04 | -7.691E-04 | -3.407E-04 | -2.927E-04 | -1.286E-04 | -1.059E-04 | -3.119E-05 | -2.051E-05 |
| 8 | 0 | -2.014E-01 | 1.33E-02 | 6.226E-03 | 4.225E-04 | -2.033E-03 | -1.021E-03 | -3.263E-04 | 1.028E-04 | 9.832E-05 | 7.072E-05 | 5.697E-07 | -8.13E-06 | -8.439E-06 | 2.942E-07 |
| 9 | 0 | -5.81E-01 | -7.437E-03 | 2.931E-02 | 2.088E-02 | -1.219E-03 | -5.621E-03 | -1.934E-03 | -8.058E-05 | 7.087E-04 | 2.604E-04 | 1.74E-04 | -1.62E-05 | -3.225E-05 | -4.885E-05 |
| 10 | 0 | -1.027E+00 | 1.137E-01 | 6.481E-03 | 4.822E-03 | -6.05E-03 | 4.319E-03 | 2.654E-03 | -3.372E-03 | -3.891E-03 | -2.169E-03 | -9.023E-04 | -9.251E-04 | -7.481E-04 | -3.42E-04 |
| 11 | 2.266 | -1.466E+00 | 6.172E-02 | 5.748E-02 | -7.104E-03 | -1.281E-02 | -1.91E-03 | 4.363E-03 | 5.985E-04 | -1.108E-03 | -5.015E-04 | 1.589E-04 | 1.586E-04 | 3.238E-06 | -2.971E-05 |
| 12 | 40.958 | -4.951E-01 | -8.312E-03 | 2.933E-02 | -6.279E-04 | 7.323E-04 | -1.974E-04 | 6.691E-04 | 9.89E-05 | -2.506E-04 | 8.532E-05 | -1.933E-04 | 8.987E-05 | 0 | 0 |
| 13 | 0 | -1.41E+00 | 6.933E-01 | -3.324E-01 | 1.712E-01 | -8.433E-02 | 3.641E-02 | -1.268E-02 | 2.147E-03 | 5.232E-04 | 1.559E-04 | -8.163E-04 | 7.713E-04 | -3.412E-04 | 5.761E-05 |
| 14 | -11.103 | -2.478E+00 | 5.864E-01 | -7.973E-02 | 7.419E-02 | -4.491E-02 | 1.544E-02 | -4.42E-03 | 4.366E-03 | -2.084E-04 | 2.05E-03 | 6.968E-04 | 3.073E-04 | -4.236E-04 | -2.284E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.807 | mm | 0.0192 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- A16 of surface 7 is "-9.71 IE-04" in the patent text, with a letter for the last digit:
  -9.711E-04.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
