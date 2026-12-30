# Zoom viewfinder with real image, 0.281 to 0.753 times

- lens: US5500703A/claim-6
- source: US5500703A
- example: Claim 6 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- half_field_deg: 33.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Eastman Kodak Company from the patent "Real image zoom viewfinder". It has 4
elements and 4 aspheric surfaces and shows the scene 0.281 to 0.753 times as large as the bare eye
sees it.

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
- Half field: 33.85 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 |
|---|---|---|---|
| 1 | 33.85 | 11.944 | 8.539 |
| 2 | 24.79 | 7.075 | 11.069 |
| 3 | 17.31 | 3.562 | 14.619 |
| 4 | 12.11 | 1.026 | 19.529 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 836.6 | 1 | 1.492 / 57.4 | element 1 |
| 2 | 7.631997 | d2 | air | asphere |
| 3 | 8.062 | 2 | 1.492 / 57.4 | element 2 |
| 4 | -13.705 | d4 | air | asphere |
| 5 | 9.150001 | 2.659 | 1.492 / 57.4 | element 3, asphere |
| 6 | -41.003 | 4.027 | air |  |
| 7 | infinity | 30.5 | 1.492 / 57.4 | long prism, drawn straight |
| 8 | infinity | 0.34 | air |  |
| 9 | 1189.061 | 1.7 | 1.492 / 57.4 | element 4, asphere |
| 10 | -11.419 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -24.242 | 5.3828E-03 | -5.986E-04 | 4.00159E-05 | -1.12165E-06 |
| 4 | -2.277 | 4.4926E-04 | 7.66821E-05 | -3.32896E-06 | -7.8848E-09 |
| 5 | -18.404 | 1.9271E-03 | -7.53617E-05 | 1.56634E-06 | -1.20728E-08 |
| 9 | 0 | -7.90616E-05 | -1.05514E-05 | 6.476E-07 | 1.54525E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.281 |  | 0.007 | printed | Claim 6 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.39 |  | 0.007 | printed | Claim 6 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.541 |  | 0.007 | printed | Claim 6 in text.md |
| angular_magnification_4 | angular magnification | paraxial, position 4 | 0.753 |  | 0.007 | printed | Claim 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -1.28, -1.23, -1.16 and -1.26 diopters on the axis for the positions 1 to 4, as
  a mean over the light beam: the rays at the edge of the pupil leave with more diopters than those
  near the axis.
- Calculated for an object at infinity: magnifications 0.284, 0.394, 0.547, 0.762 in the positions 1
  to 4; the light reaches the eye with -1.10 to -0.92 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The front lens stands still. The two lenses behind it move, or only the second one; the picture is
  turned upright by folding in the long prism, drawn straight here.
- Curvatures C are printed for the aspheric surfaces; the radii here are 1/C.
- The table was read by an AI from the text of the patent and traced before it was taken.
