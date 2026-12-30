# Zoom viewfinder with real image, 0.314 to 0.592 times

- lens: US5500703A/claim-7
- source: US5500703A
- example: Claim 7 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- half_field_deg: 30.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Eastman Kodak Company from the patent "Real image zoom viewfinder". It has 5
elements and 4 aspheric surfaces and shows the scene 0.314 to 0.592 times as large as the bare eye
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
- Half field: 30.42 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 |
|---|---|---|---|
| 1 | 30.42 | 9.87 | 1.493 |
| 2 | 25.39 | 6.608 | 4.755 |
| 3 | 20.45 | 3.513 | 7.85 |
| 4 | 16.4 | 0.491 | 10.872 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.36 | 1 | 1.492 / 57.4 | element 1 |
| 2 | 6.060999 | d2 | air | asphere |
| 3 | 6.299 | 3 | 1.492 / 57.4 | element 2 |
| 4 | 45.237 | d4 | air | asphere |
| 5 | 14.081 | 3.3 | 1.492 / 57.4 | element 3, asphere |
| 6 | -8.547 | 6.581 | air |  |
| 7 | infinity | 31.9 | 1.59 / 30.9 | long prism, drawn straight, element 4 |
| 8 | -21.67 | 0.4 | air |  |
| 9 | -46.9129 | 1.5 | 1.492 / 57.4 | element 5, asphere |
| 10 | -16.313 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.8358E-04 | -3.0295E-04 | 3.53591E-05 | -1.08845E-06 |
| 4 | 0 | 1.8813E-03 | -2.26812E-05 | 1.41501E-06 | 0 |
| 5 | 0 | -8.2882E-04 | 4.46161E-05 | -2.25528E-06 | 3.97082E-08 |
| 9 | 0 | -2.0334E-04 | 2.15567E-05 | -1.56716E-06 | 3.84381E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.314 |  | 0.007 | printed | Claim 7 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.388 |  | 0.007 | printed | Claim 7 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.48 |  | 0.007 | printed | Claim 7 in text.md |
| angular_magnification_4 | angular magnification | paraxial, position 4 | 0.592 |  | 0.007 | printed | Claim 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -1.29, -0.98, -0.82 and -1.30 diopters on the axis for the positions 1 to 4, as
  a mean over the light beam: the rays at the edge of the pupil leave with more diopters than those
  near the axis.
- Calculated for an object at infinity: magnifications 0.315, 0.391, 0.483, 0.596 in the positions 1
  to 4; the light reaches the eye with -1.17 to -0.73 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The front lens stands still. The two lenses behind it move, or only the second one; the picture is
  turned upright by folding in the long prism, drawn straight here.
- Curvatures C are printed for the aspheric surfaces; the radii here are 1/C.
- The table was read by an AI from the text of the patent and traced before it was taken.
