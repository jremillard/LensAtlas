# Viewfinder, angular magnification 0.45

- lens: US5483381A/embodiment-2
- source: US5483381A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera viewfinder of two lenses: the eye looks through it and sees the scene 0.45 times as large
as without it (an inverse Galilean telescope). The patent's title is "Reversed galilean finder
optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.4 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -919.0119 | 2 | 1.492 / 57.7 | element 1 |
| 2 | 8.0527 | 15.39 | air |  |
| 3 | -20.6345 | 3.24 | 1.492 / 57.7 | element 2 |
| 4 | -10.0297 | 15 | air | asphere |
| 5 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 4.6563E-05 | 1.1435E-06 | -1.8585E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.45 |  | 0.0055 | printed | Embodiment 2 in text.md |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -0.5 | 1/m | 0.06 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.45 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
