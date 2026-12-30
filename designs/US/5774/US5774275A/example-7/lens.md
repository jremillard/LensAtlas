# Zoom viewfinder, 0.28 to 1.67 times

- lens: US5774275A/example-7
- source: US5774275A
- example: Numerical example 7, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 7.0
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom viewfinder for a compact camera, by Canon. A real image is made inside, turned upright
by prisms and seen through an eyepiece. The prisms are given as plane blocks of glass.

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
- Half field: 7 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d6 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 1.41 | 12.53 | 2.2 | 5.51 | 2.64 |
| 2 | 6.98 | 5.28 | 3.88 | 3.83 | 4.33 |
| 3 | 10.25 | 2.77 | 3.12 | 4.59 | 3.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.85 | 0.95 | 1.84666/23.8 |  |
| 2 | 14.89 | 0.7 | air |  |
| 3 | 15.24 | 4.6 | 1.49171/57.4 |  |
| 4 | -73.81 | 0.2 | air | asphere |
| 5 | 13.48 | 3.9 | 1.49171/57.4 |  |
| 6 | -69.5 | d6 | air |  |
| 7 | -53.29 | 1 | 1.49171/57.4 |  |
| 8 | 5.002 | 1.65 | air | asphere |
| 9 | -6.46 | 1 | 1.49171/57.4 |  |
| 10 | 14.11 | d10 | air |  |
| 11 | 25 | 1 | 1.49171/57.4 |  |
| 12 | 20 | d12 | air |  |
| 13 | 15.79 | 2.3 | 1.49171/57.4 | asphere |
| 14 | -9.8 | d14 | air |  |
| 15 | 13.1 | 2.4 | 1.49171/57.4 |  |
| 16 | -25.61 | d16 | air | asphere |
| 17 | -72.48 | 1 | 1.84666/23.8 |  |
| 18 | 13.53 | 12.97 | air |  |
| 19 | 13.96 | 38.2 | 1.57090/33.8 |  |
| 20 | infinity | 2.6 | air |  |
| 21 | 31.66 | 2.4 | 1.49171/57.4 | asphere |
| 22 | -26.92 | 23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 37.33 | 2.598E-05 | 2.056E-07 | 0 | 0 |
| 8 | 0.0446 | -2.701E-04 | -4.633E-05 | 0 | 0 |
| 13 | 1.081 | -3.136E-04 | 7.052E-06 | -2.31E-07 | 6.312E-09 |
| 16 | 7.462 | 1.343E-04 | 3.811E-06 | -6.75E-08 | 0 |
| 21 | 0.1335 | -3.249E-05 | 5.921E-07 | -3.641E-09 | -1.808E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.28 |  | 0.006 | printed | Numerical example 7, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.71 |  | 0.006 | printed | Numerical example 7, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.67 |  | 0.0067 | printed | Numerical example 7, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.283, 0.717, 1.667 in the positions 1 to 3;
  the light reaches the eye with -0.97, -0.95, -1.00 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
