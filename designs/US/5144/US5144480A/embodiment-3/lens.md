# Zoom viewfinder, 0.4317 to 1.1379 times

- lens: US5144480A/embodiment-3
- source: US5144480A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 7 elements and 3 aspheric surfaces and shows the scene 0.4317 to 1.1379 times as large as the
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
- Half field: 27.7 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d9 |
|---|---|---|---|
| 1 | 27.7 | 18.2649 | 21.4851 |
| 2 | not given | 7.7415 | 27.9666 |
| 3 | 10.3 | 1.2601 | 38.4899 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -235.714 | 1.3 | 1.49108 / 57.57 | element 1 |
| 2 | 6.056 | 2.2 | air | asphere |
| 3 | 7.6264 | 2.3 | 1.49108 / 57.57 | element 2 |
| 4 | 12.058 | d4 | air |  |
| 5 | 17.7286 | 3.5 | 1.62374 / 47.1 | element 3 |
| 6 | -8.5009 | 1 | 1.86074 / 23.01 | element 4 |
| 7 | -17.7286 | 2.1 | air |  |
| 8 | -6.257 | 2.4 | 1.49108 / 57.57 | element 5 |
| 9 | -5.886 | d9 | air | asphere |
| 10 | 26.493 | 3 | 1.49108 / 57.57 | element 6 |
| 11 | -26.493 | 0.6 | air |  |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 17.4 | 1.5741 / 35.09 | plate or prism, drawn straight |
| 14 | infinity | 11.6 | air |  |
| 15 | 19.535 | 3 | 1.49108 / 57.57 | element 7, asphere |
| 16 | -29.009 | 16 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | -0.26 | -1.3565E-08 |
| 9 | -0.46 | -1.6108E-08 |
| 15 | -2.3 | -6E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4317 |  | 0.006 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.7009 |  | 0.007 | printed | Embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.1379 |  | 0.0114 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.432, 0.701, 1.138 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints 1 + K. The prism and the field lens are drawn straight; the prism turns the
  picture upright.
- The text prints the field for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
