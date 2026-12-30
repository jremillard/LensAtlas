# Zoom viewfinder, 0.45 to 1.15 times

- lens: US5570229A/embodiment-2
- source: US5570229A
- example: Second embodiment, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus, with few lenses because the prisms have curved
faces that work as lenses too. Prisms are given as straight blocks of plastic.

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
- Half field: 25.8 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d8 | d10 |
|---|---|---|---|
| 1 | 12.281 | 2.7325 | 2.6662 |
| 2 | 6.6631 | 6.9193 | 4.0972 |
| 3 | 0.5 | 5.2636 | 11.916 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.2534 | 9 | 1.58423/30.49 | asphere |
| 2 | 23.8686 | d2 | air |  |
| 3 | 7.0814 | 3.145 | 1.49241/57.66 |  |
| 4 | -10.0894 | 0.94 | air |  |
| 5 | -6.5014 | 1 | 1.58423/30.49 |  |
| 6 | -16.6484 | 0.1 | air |  |
| 7 | 5.1617 | 2.934 | 1.58423/30.49 |  |
| 8 | 3.7558 | d8 | air | asphere |
| 9 | 14.2697 | 1.77 | 1.49241/57.66 | asphere |
| 10 | -31.4344 | d10 | air |  |
| 11 | -12.7714 | 8.436 | 1.49241/57.66 |  |
| 12 | infinity | 1 | air |  |
| 13 | 11.52 | 27.5 | 1.49241/57.66 |  |
| 14 | infinity | 2.2 | air |  |
| 15 | 12.6374 | 4.3 | 1.49241/57.66 | asphere |
| 16 | -75.235 | 20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.7314E-05 | -4.6567E-06 | 6.5291E-07 | -1.8516E-08 |
| 8 | 0 | 8.8219E-04 | 6.4747E-05 | 2.4702E-06 | 0 |
| 9 | 0 | 5.669E-04 | -3.4393E-05 | 3.9154E-06 | -1.1792E-07 |
| 15 | 0 | -1.2849E-04 | 1.3471E-06 | -2.5112E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | Second embodiment, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.15 |  | 0.006 | printed | Second embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.449, 0.698, 1.146 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters.
- The patent prints no conic constants, so K = 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
