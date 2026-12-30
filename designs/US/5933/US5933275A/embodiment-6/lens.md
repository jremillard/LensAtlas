# Telescope, angular magnification 1

- lens: US5933275A/embodiment-6
- source: US5933275A
- example: Embodiment 6, in text.md
- type: afocal telescope
- elements: 18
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
- Stop: surface 37.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 2 | infinity | 2.3343 | air |  |
| 3 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 4 | -18.2085 | 2.3343 | air |  |
| 5 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 6 | -11.942 | 2 | air |  |
| 7 | infinity | 2 | air |  |
| 8 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 9 | infinity | 2.3343 | air |  |
| 10 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 11 | -18.2085 | 2.3343 | air |  |
| 12 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 13 | -11.942 | 2 | air |  |
| 14 | infinity | 2 | air |  |
| 15 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 16 | infinity | 2.3343 | air |  |
| 17 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 18 | -18.2085 | 2.3343 | air |  |
| 19 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 20 | -11.942 | 2 | air |  |
| 21 | infinity | 2 | air |  |
| 22 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 23 | infinity | 2.3343 | air |  |
| 24 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 25 | -18.2085 | 2.3343 | air |  |
| 26 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 27 | -11.942 | 2 | air |  |
| 28 | infinity | 2 | air |  |
| 29 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 30 | infinity | 2.5 | 1.6968 / 55.53 |  |
| 31 | -3.0905 | 1 | 1.80518 / 25.43 |  |
| 32 | -9.8439 | 2.2576 | air |  |
| 33 | 9.8439 | 1 | 1.80518 / 25.43 |  |
| 34 | 3.0905 | 2.5 | 1.6968 / 55.53 |  |
| 35 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 36 | -11.942 | 2 | air |  |
| 37 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.13 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.74 dioptres of that.
- The table was read by a program and not by a person.
