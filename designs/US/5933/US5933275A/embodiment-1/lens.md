# Telescope, angular magnification 1

- lens: US5933275A/embodiment-1
- source: US5933275A
- example: Embodiment 1, in text.md
- type: afocal telescope
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system: the eye looks through it and sees the object 1 times as large as without it. The
patent's title is "Optical system for non-flexible endoscopes". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.8851 | 48 | 1.6968 / 55.53 |  |
| 2 | -22.8851 | 8 | air |  |
| 3 | 22.8851 | 48 | 1.6968 / 55.53 |  |
| 4 | -22.8851 | 4 | air |  |
| 5 | infinity | 4 | air |  |
| 6 | 22.8851 | 48 | 1.6968 / 55.53 |  |
| 7 | -22.8851 | 8 | air |  |
| 8 | 22.8851 | 48 | 1.6968 / 55.53 |  |
| 9 | -22.8851 | 4 | air |  |
| 10 | infinity | 4 | air |  |
| 11 | 20.5 | 43.308 | 1.6516 / 58.52 |  |
| 12 | -7.6466 | 1 | 1.78472 / 25.71 |  |
| 13 | -16.1743 | 8 | air |  |
| 14 | 16.1743 | 1 | 1.78472 / 25.71 |  |
| 15 | 7.6466 | 43.308 | 1.6516 / 58.52 |  |
| 16 | -20.5 | 4 | air |  |
| 17 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.41 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- The table was read by a program and not by a person.
