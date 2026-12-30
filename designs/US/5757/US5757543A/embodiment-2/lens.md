# Zoom viewfinder, 0.4 to 1 times

- lens: US5757543A/embodiment-2
- source: US5757543A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co. Ltd. from the patent "Keplerian variable magnification
finder". It has 5 elements and 7 aspheric surfaces and shows the scene 0.4 to 1 times as large as
the bare eye sees it.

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
- Half field: 25.15 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.15 | 6.436 | 6.147 | 1.622 |
| 2 | 15.25 | 2.508 | 5.102 | 6.595 |
| 3 | 9.5 | 0.8 | 0.8 | 12.605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.345 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 13.757 | d2 | air |  |
| 3 | 7.427 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -197.866 | d4 | air | asphere |
| 5 | 6.724 | 3.3 | 1.49241 / 57.66 | element 3, asphere |
| 6 | 50.19 | d6 | air | asphere |
| 7 | infinity | 13 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 8 | infinity | 1 | air |  |
| 9 | 10.897 | 29.5 | 1.49241 / 57.66 | element 4 |
| 10 | infinity | 1 | air |  |
| 11 | 11.953 | 2.5 | 1.49241 / 57.66 | element 5, asphere |
| 12 | -71.502 | 17 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.5786 | 2.798E-04 | -8.2283E-07 | 0 |
| 3 | 0 | 6.3689E-04 | 2.8528E-05 | 2.045E-06 |
| 4 | -0.4915 | 1.2989E-03 | 3.4004E-05 | 3.3236E-06 |
| 5 | 0 | 4.6744E-04 | 4.1905E-05 | -1.3619E-06 |
| 6 | 0.7518 | 1.367E-03 | 7.2229E-05 | 6.0766E-07 |
| 11 | -0.069 | 4.6692E-04 | -1.3707E-05 | 8.706E-07 |
| 12 | 0.4493 | 6.4654E-04 | -1.9483E-05 | 1.306E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.63 |  | 0.0063 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1 |  | 0.01 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.400, 0.633, 1.000 in the positions 1 to 3;
  the light reaches the eye with 0.00 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
