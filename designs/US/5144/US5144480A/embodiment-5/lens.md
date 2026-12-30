# Zoom viewfinder, 0.3773 to 0.9551 times

- lens: US5144480A/embodiment-5
- source: US5144480A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 7 elements and 3 aspheric surfaces and shows the scene 0.3773 to 0.9551 times as large as the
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
- Half field: 31.35 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d9 |
|---|---|---|---|
| 1 | 31.35 | 17.6113 | 22.1782 |
| 2 | not given | 7.5325 | 28.5209 |
| 3 | 12.45 | 1.2456 | 38.5358 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.0107 | 1.5 | 1.49108 / 57.57 | element 1 |
| 2 | 5.4223 | 2.8 | air | asphere |
| 3 | 8.131 | 2.8 | 1.49108 / 57.57 | element 2 |
| 4 | 14.3644 | d4 | air |  |
| 5 | 20.9808 | 3.8 | 1.62374 / 47.1 | element 3 |
| 6 | -7.5178 | 1 | 1.86074 / 23.01 | element 4 |
| 7 | -15.0705 | 2.2 | air |  |
| 8 | -5.3189 | 2.4 | 1.49108 / 57.57 | element 5 |
| 9 | -5.1795 | d9 | air | asphere |
| 10 | 26 | 3.2 | 1.49108 / 57.57 | element 6 |
| 11 | -26 | 0.6 | air |  |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 36.75 | 1.56883 / 56.05 | plate or prism, drawn straight |
| 14 | infinity | 0.5 | air |  |
| 15 | 20.988 | 3.2 | 1.49108 / 57.57 | element 7, asphere |
| 16 | -30.012 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.45 | -2.556E-05 | -4.13E-07 | -2.1592E-08 | -5.3411E-10 |
| 9 | -0.4 | 2.0029E-06 | 9.8906E-07 | -1.278E-07 | 3.3668E-12 |
| 15 | -2.35 | 0 | 0 | -3E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.3773 |  | 0.006 | printed | Embodiment 5 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.6014 |  | 0.006 | printed | Embodiment 5 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.9551 |  | 0.0096 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.377, 0.601, 0.955 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints 1 + K. The prism and the field lens are drawn straight; the prism turns the
  picture upright.
- The text prints the field for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
