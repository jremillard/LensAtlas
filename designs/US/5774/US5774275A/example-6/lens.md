# Zoom viewfinder, 0.29 to 1.74 times

- lens: US5774275A/example-6
- source: US5774275A
- example: Numerical example 6, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 6.95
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
- Half field: 6.95 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d6 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 1.18 | 12.53 | 2.2 | 5.22 | 2.64 |
| 2 | 6.66 | 5.39 | 3.86 | 3.56 | 4.3 |
| 3 | 10.02 | 2.78 | 3.11 | 4.31 | 3.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.44 | 0.9 | 1.84666/23.8 |  |
| 2 | 16.22 | 0.85 | air |  |
| 3 | 19.32 | 4.1 | 1.49171/57.4 |  |
| 4 | -60.3 | 0.2 | air | asphere |
| 5 | 12.98 | 4.2 | 1.51633/64.2 |  |
| 6 | -101.4 | d6 | air |  |
| 7 | -33.93 | 1 | 1.49171/57.4 |  |
| 8 | 6.105 | 1.65 | air | asphere |
| 9 | -6.26 | 1 | 1.49171/57.4 |  |
| 10 | 11.27 | d10 | air |  |
| 11 | 25 | 1 | 1.49171/57.4 |  |
| 12 | 20 | d12 | air |  |
| 13 | 12.68 | 2.3 | 1.49171/57.4 | asphere |
| 14 | -11.38 | d14 | air |  |
| 15 | 13.33 | 2.2 | 1.49171/57.4 |  |
| 16 | -23.91 | d16 | air | asphere |
| 17 | -32.35 | 1 | 1.58306/30.2 |  |
| 18 | 10.11 | 13.79 | air |  |
| 19 | 13 | 36.3 | 1.52540/56.3 |  |
| 20 | infinity | 2.6 | air |  |
| 21 | 30.47 | 2.4 | 1.49171/57.4 | asphere |
| 22 | -27.85 | 23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 18.47 | 1.797E-05 | 1.439E-07 | -7.485E-10 |
| 8 | -0.04565 | -6.537E-04 | -3.877E-05 | 0 |
| 13 | 0.663 | -3.051E-04 | 3.431E-06 | -6E-08 |
| 16 | 7.462 | 1.434E-04 | 1.978E-05 | -1.261E-06 |
| 21 | -1.107 | -3.594E-05 | 1.099E-06 | -1.97E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.29 |  | 0.006 | printed | Numerical example 6, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.73 |  | 0.006 | printed | Numerical example 6, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.74 |  | 0.007 | printed | Numerical example 6, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.294, 0.733, 1.736 in the positions 1 to 3;
  the light reaches the eye with -0.97 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
