# Zoom viewfinder, 0.4 to 1.43 times

- lens: US5581400A/embodiment-1
- source: US5581400A
- example: Numerical data, embodiment 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system with
low-hygroscopic organic material". It has 6 elements and 5 aspheric surfaces and shows the scene 0.4
to 1.43 times as large as the bare eye sees it.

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
- Half field: 27.9 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d6 |
|---|---|---|---|
| 1 | 27.9 | 17.1657 | 0.7959 |
| 2 | 14.8 | 6.5974 | 6.326 |
| 3 | 7.6 | 0.8007 | 17.1588 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.546 | 1.2 | 1.58423 / 30.49 | element 1 |
| 2 | 5.3511 | 2.623 | air | asphere |
| 3 | -15.9103 | 1.2 | 1.58423 / 30.49 | element 2 |
| 4 | -292.115 | d4 | air | asphere |
| 5 | 15.5858 | 5 | 1.5254 / 56.25 | element 3, asphere |
| 6 | -9.4527 | d6 | air |  |
| 7 | -74.3095 | 28 | 1.5254 / 56.25 | element 4, asphere |
| 8 | infinity | 1 | air |  |
| 9 | 19.5732 | 26.5 | 1.5254 / 56.25 | element 5 |
| 10 | infinity | 2.241 | air |  |
| 11 | 18.6988 | 2.8 | 1.49241 / 57.66 | element 6 |
| 12 | -23.6975 | 20.205 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.3427E-04 | 9.7945E-06 | 1.0076E-07 |
| 4 | 0 | -4.9994E-04 | -1.0933E-05 | 1.0319E-06 |
| 5 | 0 | -4.5282E-04 | 3.1163E-06 | 4.9309E-07 |
| 7 | 0 | -3.8875E-05 | 2.2624E-06 | -3.0842E-07 |
| 12 | 0 | 7.1235E-05 | -4.1488E-07 | 6.4323E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Numerical data, embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.75 |  | 0.0075 | printed | Numerical data, embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.43 |  | 0.0143 | printed | Numerical data, embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.398, 0.743, 1.420 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The patent prints -0.5 diopter.
- The table was read by an AI from the text of the patent and traced before it was taken.
