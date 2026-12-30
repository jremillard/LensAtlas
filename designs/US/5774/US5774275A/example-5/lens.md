# Zoom viewfinder, 0.28 to 1.7 times

- lens: US5774275A/example-5
- source: US5774275A
- example: Numerical example 5, in text.md
- type: viewfinder
- elements: 10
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

| position | d6 | d10 | d12 | d14 |
|---|---|---|---|---|
| 1 | 1.41 | 14.56 | 6.1 | 2.64 |
| 2 | 6.89 | 9.08 | 4.22 | 4.32 |
| 3 | 10.25 | 5.72 | 5.18 | 3.56 |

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
| 11 | 20.6 | 2.7 | 1.49171/57.4 | asphere |
| 12 | -10.39 | d12 | air |  |
| 13 | 12.22 | 2.4 | 1.49171/57.4 |  |
| 14 | -18.44 | d14 | air | asphere |
| 15 | -72.48 | 1 | 1.84666/23.8 |  |
| 16 | 13.53 | 13.15 | air |  |
| 17 | 13.96 | 38.2 | 1.57090/33.8 |  |
| 18 | infinity | 2.6 | air |  |
| 19 | 31.66 | 2.4 | 1.49171/57.4 | asphere |
| 20 | -26.92 | 23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 37.33 | 2.598E-05 | 2.056E-07 | 0 | 0 |
| 8 | 0.0446 | -2.701E-04 | -4.268E-05 | 0 | 0 |
| 11 | -0.9018 | -2.387E-04 | 9.369E-06 | -2.31E-07 | 6.312E-09 |
| 14 | 7.462 | 2.605E-06 | 5.499E-06 | -6.75E-08 | 0 |
| 19 | 0.1335 | -3.249E-05 | 5.921E-07 | -3.641E-09 | -1.808E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.28 |  | 0.006 | printed | Numerical example 5, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.71 |  | 0.006 | printed | Numerical example 5, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.7 |  | 0.022 | printed | Numerical example 5, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.283, 0.712, 1.680 in the positions 1 to 3;
  the light reaches the eye with -0.97, -1.02, -0.99 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
