# Zoom viewfinder, 0.4 to 1 times

- lens: US5757543A/embodiment-3
- source: US5757543A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co. Ltd. from the patent "Keplerian variable magnification
finder". It has 5 elements and 6 aspheric surfaces and shows the scene 0.4 to 1 times as large as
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
- Half field: 25.2 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.2 | 5.794 | 6.239 | 0.8 |
| 2 | 15.35 | 1.771 | 5.305 | 5.756 |
| 3 | 9.55 | 0.8 | 0.8 | 11.232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.184 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.723 | d2 | air | asphere |
| 3 | 5.859 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 14.897 | d4 | air | asphere |
| 5 | 7.107 | 3.3 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -36.842 | d6 | air | asphere |
| 7 | infinity | 16 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 8 | infinity | 1 | air |  |
| 9 | 10.635 | 25 | 1.49241 / 57.66 | element 4 |
| 10 | infinity | 3.5 | air |  |
| 11 | 16.187 | 2.9 | 1.49241 / 57.66 | element 5 |
| 12 | -26.932 | 17 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.8002E-04 | -1.6463E-05 | -5.3504E-07 | 0 |
| 3 | 0 | 5.5947E-04 | -1.201E-05 | 1.0077E-06 | 0 |
| 4 | 0.0967 | 1.6063E-03 | 2.1951E-05 | 1.5483E-06 | 0 |
| 5 | 0 | 3.4414E-04 | 2.7247E-05 | -5.4641E-07 | 0 |
| 6 | 0.612 | 1.0511E-03 | 5.4572E-05 | 0 | 0 |
| 12 | -0.2299 | 8.5111E-05 | -1.2033E-06 | 4.4531E-08 | -5.4536E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.63 |  | 0.0063 | printed | Embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1 |  | 0.01 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.400, 0.633, 1.000 in the positions 1 to 3;
  the light reaches the eye with -0.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The patent prints A6 of surface 2 with 10^5. It must be 10^-5: the minus sign of the power was
  lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
