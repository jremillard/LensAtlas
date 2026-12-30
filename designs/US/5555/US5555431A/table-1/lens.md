# Zoom viewfinder, -0.39 to -1.172 times

- lens: US5555431A/table-1
- source: US5555431A
- example: Table 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 32.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd. from the patent "Variable magnification
finder". It has 7 elements and 6 aspheric surfaces and shows the scene -0.39 to -1.172 times as
large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 32.95 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|
| 1 | 32.95 | 6.236 | 14 | 17.67 |
| 2 | 15.9 | 6.427 | 3.657 | 27.819 |
| 3 | 10.5 | 1 | 1 | 35.904 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.021 | 0.8 | 1.492 / 57.4 | element 1 |
| 2 | 21.718 | d2 | air | asphere |
| 3 | 20 | 0.8 | 1.492 / 57.4 | element 2 |
| 4 | 15.364 | 1.03 | air |  |
| 5 | 16.684 | 0.8 | 1.492 / 57.4 | element 3, asphere |
| 6 | 7.169 | d6 | air | asphere |
| 7 | 17.049 | 2.07 | 1.492 / 57.4 | element 4, asphere |
| 8 | -25.83 | 1.65 | air |  |
| 9 | -19.619 | 2.45 | 1.492 / 57.4 | element 5, asphere |
| 10 | -9.006 | d10 | air |  |
| 11 | 25.574 | 5.5 | 1.492 / 57.4 | element 6 |
| 12 | infinity | 4.8 | air |  |
| 13 | infinity | 14.8 | 1.492 / 57.4 | plate or prism, drawn straight |
| 14 | infinity | 11.11 | air |  |
| 15 | 32.868 | 2.34 | 1.492 / 57.4 | element 7, asphere |
| 16 | -21.495 | 18.95 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.069989 | -1.0019439E-04 | -8.6741314E-07 | 0 | 0 |
| 5 | -19.107742 | -4.6861886E-03 | 2.5666468E-04 | -1.0889761E-05 | 2.1014519E-07 |
| 6 | -13.21663 | -2.0765375E-03 | 9.9140566E-05 | -3.5976467E-06 | 6.172112E-08 |
| 7 | -59.009749 | 8.1157548E-04 | -4.2650485E-05 | 1.2636884E-06 | -1.9564138E-08 |
| 9 | 1.6088563 | -1.0512548E-04 | 1.7724245E-07 | -1.598323E-07 | 4.7707047E-09 |
| 15 | 17.411573 | -3.2605942E-05 | -2.7274708E-07 | 1.2476988E-08 | -1.4327874E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | -0.39 |  | 0.006 | printed | Table 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | -1.172 |  | 0.006 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.390, 0.794, 1.172 in the positions 1 to 3;
  the light reaches the eye with 0.00 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The radius of surface 8 is printed as -15.364, the number of surface 4 with a minus sign, and
  cannot be right: the light would reach the eye with -6 to -18 diopters. Used here: -25.83,
  calculated. With this one value the light leaves parallel at all three positions, and both printed
  magnifications come out in all digits.
- The middle value of the space D6 is printed as 6.657. Used here: 3.657. The three spaces then add
  up to 37.90 at every position, as they do in the other two examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
