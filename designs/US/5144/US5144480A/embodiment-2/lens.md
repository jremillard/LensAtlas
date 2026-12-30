# Zoom viewfinder, 0.3523 to 0.8024 times

- lens: US5144480A/embodiment-2
- source: US5144480A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 33.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 7 elements and 3 aspheric surfaces and shows the scene 0.3523 to 0.8024 times as large as the
bare eye sees it.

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
- Half field: 33.15 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d9 |
|---|---|---|---|
| 1 | 33.15 | 15.6511 | 20.5556 |
| 2 | not given | 7.1974 | 25.7907 |
| 3 | 14.8 | 1.6303 | 33.6434 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -124.6175 | 1.5 | 1.49108 / 57.57 | element 1 |
| 2 | 4.9184 | 2.8 | air | asphere |
| 3 | 7.8908 | 2.8 | 1.49108 / 57.57 | element 2 |
| 4 | 15.259 | d4 | air |  |
| 5 | 19.054 | 3.8 | 1.62374 / 47.1 | element 3 |
| 6 | -7.3191 | 1 | 1.86074 / 23.01 | element 4 |
| 7 | -14.5631 | 2.2 | air |  |
| 8 | -5.1321 | 2.4 | 1.49108 / 57.57 | element 5 |
| 9 | -4.9883 | d9 | air | asphere |
| 10 | 24.3 | 3.2 | 1.49108 / 57.57 | element 6 |
| 11 | -24.3 | 0.59 | air |  |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 36.75 | 1.56883 / 56.05 | plate or prism, drawn straight |
| 14 | infinity | 0.5 | air |  |
| 15 | 20.988 | 3.2 | 1.49108 / 57.57 | element 7, asphere |
| 16 | -30.012 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.55 | -1.2171E-05 | -7.7037E-08 | -1.667E-08 | -3.379E-10 |
| 9 | -0.44 | 1.0777E-06 | -7.8899E-07 | -7.4134E-08 | -3.0613E-09 |
| 15 | -2.35 | 0 | 0 | -3E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.3523 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.5323 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.8024 |  | 0.008 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.352, 0.532, 0.802 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints 1 + K. The prism and the field lens are drawn straight; the prism turns the
  picture upright.
- The text prints the field for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
