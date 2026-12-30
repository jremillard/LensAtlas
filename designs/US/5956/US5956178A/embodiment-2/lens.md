# Zoom viewfinder, 0.455 to 1.137 times

- lens: US5956178A/embodiment-2
- source: US5956178A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian variable magnification
viewfinder". It has 5 elements and 4 aspheric surfaces and shows the scene 0.455 to 1.137 times as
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
- Half field: 27.55 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 27.55 | 15.68203 | 0.40601 | 16.47599 |
| 2 | not given | 9.63273 | 1.30287 | 21.62843 |
| 3 | 10.5 | 4.68338 | 4.69696 | 23.18369 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.9599 | 1 | 1.58518 / 30.24 | element 1 |
| 2 | 11.2349 | d2 | air | asphere |
| 3 | 7.9065 | 2.9 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -11.1076 | d4 | air |  |
| 5 | 14.4166 | 1 | 1.58518 / 30.24 | element 3 |
| 6 | 6.9057 | d6 | air |  |
| 7 | 13.8863 | 3 | 1.49108 / 57.57 | element 4, asphere |
| 8 | -29.2272 | 3.8399 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 10 | infinity | 8.39 | air |  |
| 11 | infinity | 15.24 | 1.5711 / 33.59 | plate or prism, drawn straight |
| 12 | infinity | 1 | air |  |
| 13 | 20.3196 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 14 | -20.3618 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2397 | -3.1587E-06 | -1.1635E-05 | 1.7108E-06 | -5.1839E-08 | 0 | 0 | 0 |
| 3 | -2.2752 | -6.0876E-05 | 1.6172E-06 | -5.0885E-07 | 6.4925E-09 | 2.056E-10 | 7.5033E-11 | -1.2207E-11 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -4.3287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.455 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.719 |  | 0.0072 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.137 |  | 0.0114 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.455, 0.719, 1.137 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- Misprint corrected: d2 at the long end is printed as 5.69696 and taken as 4.69696, because the
  three spaces add up to 32.564 at both other positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
