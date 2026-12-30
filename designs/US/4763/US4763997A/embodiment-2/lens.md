# Viewfinder, angular magnification 0.59

- lens: US4763997A/embodiment-2
- source: US4763997A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.59 times as large as without it. The
patent's title is "Viewfinder optical system of inverted Galilean type with great magnification".
Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.8 mm for
  drawings.
- Half field: 27.2 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 1.2 | 1.4914 |  |
| 2 | 10.7 | 5 | air |  |
| 3 | -49.6 | 18.3 | 1.4914 |  |
| 4 | -20 | 15 | air |  |
| 5 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.59 |  | 0.0024 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The table was read by a program and not by a person.
