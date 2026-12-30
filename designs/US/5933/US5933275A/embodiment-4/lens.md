# Telescope, angular magnification 1

- lens: US5933275A/embodiment-4
- source: US5933275A
- example: Embodiment 4, in text.md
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
patent's title is "Optical system for non-flexible endoscopes". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.929 | 43.7 | 1.62004 / 30.26 |  |
| 2 | infinity | 2.657 | air |  |
| 3 | 30.2291 | 3 | 1.883 / 40.78 |  |
| 4 | -30.2291 | 2.657 | air |  |
| 5 | infinity | 43.7 | 1.62004 / 36.26 |  |
| 6 | -18.929 | 4 | air |  |
| 7 | infinity | 4 | air |  |
| 8 | 18.929 | 43.7 | 1.62004 / 36.26 |  |
| 9 | infinity | 2.657 | air |  |
| 10 | 30.2291 | 3 | 1.883 / 40.78 |  |
| 11 | -30.2291 | 2.657 | air |  |
| 12 | infinity | 43.7 | 1.62004 / 36.26 |  |
| 13 | -18.929 | 4 | air |  |
| 14 | infinity | 4 | air |  |
| 15 | 18.929 | 43.7 | 1.62004 / 36.26 |  |
| 16 | infinity | 2 | 1.56384 / 60.7 |  |
| 17 | -6.356 | 1 | 1.76182 / 26.55 |  |
| 18 | -12.8029 | 3.2357 | air |  |
| 19 | 12.8029 | 1 | 1.76182 / 26.55 |  |
| 20 | 6.356 | 2 | 1.56384 / 60.7 |  |
| 21 | infinity | 43.7 | 1.62004 / 36.26 |  |
| 22 | -18.929 | 4 | air |  |
| 23 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.52 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.11 dioptres of that.
- The table was read by a program and not by a person.
