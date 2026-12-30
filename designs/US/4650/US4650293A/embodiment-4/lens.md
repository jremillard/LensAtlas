# Viewfinder, angular magnification 0.691

- lens: US4650293A/embodiment-4
- source: US4650293A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.691 times as large as without it. The
patent's title is "Albada finder optical system of inverted Galilean type". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.1 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -266.02 | 1 | 1.4914 / 57.9 |  |
| 2 | 20 | 4 | air | asphere |
| 3 | 75.198 | 24.5 | 1.4914 / 57.9 |  |
| 4 | -39.4 | 1.1 | air | asphere |
| 5 | infinity | 1.2 | 1.515 / 51.45 |  |
| 6 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.6 |
| 4 | -4.5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.691 |  | 0.0028 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface | -1.016 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.02 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
- The aspheric table was missing here and was added from the text of the patent. The patent prints
  epsilon, which is 1 + K.
