# Projection zoom lens, 7 elements, 1 to 1.15 mm

- lens: US9323032B2/example-4
- source: US9323032B2
- example: Example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Variable magnification projection optical system
and projection display apparatus". It has 7 elements with 4 aspheric surfaces. The focal length is 1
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

| position | focal length | F-number | half field (deg) | d9 | d13 | d15 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.319 | 0.194 | 0.6186984 | 93.79 |
| 2 | 1.1 | not given | not given | 0.852 | 0.082 | 0.6182727 | 93.79 |
| 3 | 1.15 | not given | not given | 1.083 | 0.025 | 0.6192432 | 93.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.886 | 0.254 | 1.491 / 57.58 | asphere |
| 2 | -11.973 | 0.351 | air | asphere |
| 3 | -2.199 | 0.063 | 1.4875 / 70.23 |  |
| 4 | 0.982 | 1.485 | air |  |
| 5 | 2.37 | 0.217 | 1.7432 / 49.34 |  |
| 6 | -6.335 | 1.79 | air |  |
| 7 | 12.9 | 0.283 | 1.6031 / 60.64 |  |
| 8 | -0.945 | 0.11 | 1.8467 / 23.78 |  |
| 9 | -2.373 | d9 | air |  |
| 10 | -0.715 | 0.249 | 1.491 / 57.58 | asphere |
| 11 | -0.982 | 0.025 | air | asphere |
| 12 | 2.996 | 0.329 | 1.6204 / 60.29 |  |
| 13 | -2.367 | d13 | air |  |
| 14 | infinity | 1.333 | 1.5163 / 64.14 | plane plate |
| 15 | infinity | d15 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 61.4925 | -9.46053E-02 | 1.13206E+00 | -2.70634E+00 | 4.89244E+00 | -6.30854E+00 | 7.58144E+00 | -8.86194E+00 | 5.77195E+00 | 2.6311E+00 | -7.81862E+00 | 2.2471E+00 | 8.31555E+00 | -1.00432E+01 | 3.57015E+00 |
| 2 | -2086.63 | -1.04884E-01 | 7.46472E-01 | 1.53528E-01 | -7.52576E+00 | 2.10342E+01 | -1.61955E+01 | -1.79718E+01 | 3.22036E+01 | -2.30306E+01 | 6.39471E+01 | -1.00117E+02 | 3.32538E+01 | 3.53683E+01 | -2.16887E+01 |
| 10 | -0.01483 | -5.10584E-02 | 7.83006E-01 | -1.34809E+00 | 5.81564E+00 | -1.81151E+01 | 1.63214E+01 | 1.22308E+02 | -3.85029E+02 | 3.9307E+02 | -3.52001E+02 | 7.60699E+02 | -7.4846E+01 | -1.74187E+03 | 1.39417E+03 |
| 11 | 0.01067 | 3.89983E-03 | -1.90925E-01 | 6.35155E+00 | -4.64358E+01 | 2.16948E+02 | -6.1428E+02 | 8.17104E+02 | 5.34359E+02 | -3.60127E+03 | 4.33777E+03 | 5.4442E+02 | -5.68196E+03 | 4.79899E+03 | -1.30485E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 10 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 10 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
