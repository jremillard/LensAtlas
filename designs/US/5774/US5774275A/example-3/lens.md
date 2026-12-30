# Zoom viewfinder, 0.38 to 1.02 times

- lens: US5774275A/example-3
- source: US5774275A
- example: Numerical example 3, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 10.4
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
- Half field: 10.4 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 2.85 | 16.5 | 3.31 |
| 2 | 10.57 | 4.42 | 7.66 |
| 3 | 18.3 | 1.87 | 2.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.61 | 3.6 | 1.49171/57.4 | asphere |
| 2 | -65.72 | d2 | air |  |
| 3 | -12.73 | 1.35 | 1.49171/57.4 | asphere |
| 4 | 16.75 | d4 | air | asphere |
| 5 | 26.99 | 5.6 | 1.49171/57.4 |  |
| 6 | -11 | d6 | air | asphere |
| 7 | 16.22 | 4.15 | 1.49171/57.4 |  |
| 8 | -2080 | 40.5 | air |  |
| 9 | 24.41 | 1 | 1.58306/30.2 |  |
| 10 | 9.38 | 0.62 | air |  |
| 11 | 10.39 | 3.43 | 1.49171/57.4 |  |
| 12 | -12.34 | 36.25 | air | asphere |
| 13 | 16.22 | 4.16 | 1.49171/57.4 |  |
| 14 | -2080 | 32.99 | air |  |
| 15 | 25.55 | 4.6 | 1.49171/57.4 | asphere |
| 16 | -27.46 | 22.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.182 | 1.059E-05 | 1.057E-07 | 3.481E-09 | 0 |
| 3 | -2.025 | 2.674E-04 | -1.061E-05 | 0 | 0 |
| 4 | 3.933 | 2.569E-05 | -7.558E-06 | 0 | 0 |
| 6 | -1.52 | 2.695E-05 | -1.69E-06 | 2.162E-08 | -1.756E-11 |
| 12 | 0.1748 | 5.224E-05 | 0 | 0 | 0 |
| 15 | 2.387 | -5.435E-05 | -3.272E-08 | -3.611E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.38 |  | 0.006 | printed | Numerical example 3, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.8 |  | 0.006 | printed | Numerical example 3, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.02 |  | 0.006 | printed | Numerical example 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.380, 0.799, 1.015 in the positions 1 to 3;
  the light reaches the eye with -0.95 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
