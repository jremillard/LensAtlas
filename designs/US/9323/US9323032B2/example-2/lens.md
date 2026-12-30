# Projection zoom lens, 8 elements, 1 to 1.15 mm

- lens: US9323032B2/example-2
- source: US9323032B2
- example: Example 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Variable magnification projection optical system
and projection display apparatus". It has 8 elements with 4 aspheric surfaces. The focal length is 1
to 1.15 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.13 | 0.217 | 0.6199971 | 93.868 |
| 2 | 1.1 | not given | not given | 0.705 | 0.123 | 0.6206311 | 93.868 |
| 3 | 1.15 | not given | not given | 0.955 | 0.076 | 0.6209506 | 93.868 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.562 | 0.279 | 1.491 / 57.58 | asphere |
| 2 | -6.916 | 0.25 | air | asphere |
| 3 | -1.773 | 0.063 | 1.5317 / 48.84 |  |
| 4 | 0.98 | 1.134 | air |  |
| 5 | 2.519 | 0.222 | 1.7234 / 37.95 |  |
| 6 | -4.414 | 1.848 | air |  |
| 7 | -353.146 | 0.284 | 1.6031 / 60.64 |  |
| 8 | -0.963 | 0.081 | 1.8467 / 23.78 |  |
| 9 | -1.982 | d9 | air |  |
| 10 | -1.714 | 0.152 | 1.491 / 57.58 | asphere |
| 11 | -1.468 | 0.131 | air | asphere |
| 12 | -2.178 | 0.201 | 1.5673 / 42.82 |  |
| 13 | 1.505 | 0.604 | 1.6968 / 55.53 |  |
| 14 | -1.435 | d14 | air |  |
| 15 | infinity | 1.334 | 1.5163 / 64.14 | plane plate |
| 16 | infinity | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 111.402 | 1.88927E-02 | 5.6932E-01 | -2.09058E+00 | 6.46864E+00 | -1.12223E+01 | 1.12813E+01 | -6.41505E+00 | 9.70374E+00 | -4.78172E+01 | 1.19694E+02 | -1.62133E+02 | 1.28954E+02 | -5.9802E+01 | 1.32244E+01 |
| 2 | 68.6906 | 2.76414E-02 | 2.99983E-01 | 3.88689E-01 | -6.01231E+00 | 2.24306E+01 | -3.70535E+01 | 4.39392E+01 | -1.04852E+02 | 1.99845E+02 | -1.23162E+02 | -8.46265E+01 | 9.84647E+01 | 2.47129E+01 | -3.41456E+01 |
| 10 | 0.04263 | 0 | 9.27842E-02 | -5.75406E-01 | 2.52726E+00 | 4.88381E+00 | -3.49419E+01 | 4.40189E+01 | 2.10206E+01 | 1.23745E+01 | -2.09532E+02 | 6.93309E+01 | 4.08009E+02 | -4.48698E+02 | 1.30586E+02 |
| 11 | 0.62814 | 0 | 2.26427E-01 | 2.0426E-01 | -7.46872E-01 | 6.63793E+00 | -1.5395E+01 | 1.37807E+01 | 1.43915E+01 | -1.34207E+02 | 3.81305E+02 | -2.9959E+02 | -4.70429E+02 | 9.19223E+02 | -4.16333E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 4 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
