# Telescope, angular magnification 1

- lens: US5933275A/embodiment-5
- source: US5933275A
- example: Embodiment 5, in text.md
- type: afocal telescope
- elements: 10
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
- Stop: surface 21.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.3588 | 48 | 1.6968 / 55.53 |  |
| 2 | -30.0463 | 1 | air |  |
| 3 | 97.2779 | 4 | 1.6968 / 55.53 |  |
| 4 | -97.2779 | 1 | air |  |
| 5 | 30.0463 | 48 | 1.6968 / 55.53 |  |
| 6 | -21.3588 | 4 | air |  |
| 7 | infinity | 4 | air |  |
| 8 | 21.3588 | 48 | 1.6968 / 55.53 |  |
| 9 | -30.0463 | 1 | air |  |
| 10 | 97.2779 | 4 | 1.6968 / 55.53 |  |
| 11 | -97.2779 | 1 | air |  |
| 12 | 30.0463 | 48 | 1.6968 / 55.53 |  |
| 13 | -21.3588 | 4 | air |  |
| 14 | infinity | 4 | air |  |
| 15 | 20.5 | 48.0239 | 1.6968 / 55.53 |  |
| 16 | -8.6889 | 1 | 1.78472 / 25.71 |  |
| 17 | -19.8229 | 1 | air |  |
| 18 | 19.8229 | 1 | 1.78472 / 25.71 |  |
| 19 | 8.6889 | 48.0239 | 1.6968 / 55.53 |  |
| 20 | -20.5 | 4 | air |  |
| 21 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.38 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- The table was read by a program and not by a person.
