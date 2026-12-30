# Zoom viewfinder, 0.34 to 0.9 times

- lens: US5774275A/example-2
- source: US5774275A
- example: Numerical example 2, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 10.0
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
- Half field: 10 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 2.42 | 15.94 | 2.82 |
| 2 | 9.84 | 4.33 | 7.01 |
| 3 | 17.27 | 1.87 | 2.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.96 | 3.7 | 1.49171/57.4 | asphere |
| 2 | -78.93 | d2 | air |  |
| 3 | -13.83 | 1.3 | 1.49171/57.4 | asphere |
| 4 | 14.01 | d4 | air | asphere |
| 5 | 21.08 | 5.8 | 1.49171/57.4 |  |
| 6 | -11.49 | d6 | air | asphere |
| 7 | 15.6 | 4 | 1.49171/57.4 |  |
| 8 | -2000 | 41.12 | air |  |
| 9 | 24.61 | 1 | 1.58306/30.2 |  |
| 10 | 10.93 | 0.6 | air |  |
| 11 | 12.06 | 3.3 | 1.49171/57.4 |  |
| 12 | -12.62 | 33.79 | air | asphere |
| 13 | 15.6 | 4 | 1.49171/57.4 |  |
| 14 | -2000 | 32.33 | air |  |
| 15 | 33.2 | 4.6 | 1.49171/57.4 | asphere |
| 16 | -22.05 | 22.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.36E-07 | 3.912E-07 | 3.711E-10 | 2.921E-11 |
| 3 | -1.488 | 3.164E-04 | -1.483E-05 | 0 | 0 |
| 4 | 3.051 | -6.825E-05 | -1.041E-05 | 0 | 0 |
| 6 | -1.196 | 9.426E-05 | -1.936E-06 | 3.032E-08 | -1.031E-10 |
| 12 | 0.2879 | 6.255E-05 | 0 | 0 | 0 |
| 15 | 6.746 | -7.071E-05 | 4.258E-07 | -1.291E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.34 |  | 0.006 | printed | Numerical example 2, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.71 |  | 0.006 | printed | Numerical example 2, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.9 |  | 0.006 | printed | Numerical example 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.338, 0.709, 0.901 in the positions 1 to 3;
  the light reaches the eye with -0.94 diopters.
- Examples 1 and 4 of the patent are left out: they are not sharp for the eye as printed. In example
  1 a distance of the lens is about 10 mm too short, in example 4 two radii are copies of other
  ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
