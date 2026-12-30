# Telescope, angular magnification 1

- lens: US5933275A/embodiment-7
- source: US5933275A
- example: Embodiment 7, in text.md
- type: afocal telescope
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system: the eye looks through it and sees the object 1 times as large as without it. The
patent's title is "Optical system for non-flexible endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 25.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 2 | -51.1053 | 27.5 | air |  |
| 3 | 26.3094 | 3 | 1.7725 / 49.6 |  |
| 4 | -26.3094 | 27.5 | air |  |
| 5 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 6 | -51.1053 | 4 | air |  |
| 7 | infinity | 4 | air |  |
| 8 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 9 | -51.1053 | 27.5 | air |  |
| 10 | 26.3094 | 3 | 1.7725 / 49.6 |  |
| 11 | -26.3094 | 27.5 | air |  |
| 12 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 13 | -51.1053 | 4 | air |  |
| 14 | infinity | 4 | air |  |
| 15 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 16 | -51.1053 | 25.3913 | air |  |
| 17 | 68.257 | 3 | 1.58913 / 61.18 |  |
| 18 | -6.9277 | 1 | 1.84666 / 23.78 |  |
| 19 | -14.8299 | 1 | air |  |
| 20 | 14.8299 | 1 | 1.84666 / 23.78 |  |
| 21 | 6.9277 | 3 | 1.58913 / 61.18 |  |
| 22 | -68.257 | 25.3913 | air |  |
| 23 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 24 | -51.1053 | 4 | air |  |
| 25 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.16 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.24 dioptres of that.
- The table was read by a program and not by a person.
