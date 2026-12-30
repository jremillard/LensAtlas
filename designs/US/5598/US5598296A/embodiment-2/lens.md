# Telescope, angular magnification 6.96

- lens: US5598296A/embodiment-2
- source: US5598296A
- example: Embodiment 2, in text.md
- type: afocal telescope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system: the eye looks through it and sees the object 6.96 times as large as without it.
The patent's title is "Prismatic telescope optical system". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter 20.
- Half field: 3.49 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.084 | 4.2 | 1.50977 / 62.1 |  |
| 2 | -37.5023 | 1.5 | 1.62606 / 39.21 |  |
| 3 | -159.9508 | 17.9887 | air |  |
| 4 | infinity | 43.85 | 1.883 / 40.78 |  |
| 5 | infinity | 1.9 | air |  |
| 6 | infinity | 43.85 | 1.883 / 40.78 |  |
| 7 | infinity | 15.5 | air |  |
| 8 | 279.7727 | 1.2 | 1.7847 / 26.3 |  |
| 9 | 11.1726 | 6 | 1.58313 / 59.38 |  |
| 10 | -13.7884 | 0.25 | air |  |
| 11 | 13.6542 | 4 | 1.58913 / 61.18 |  |
| 12 | -37.7519 | 11 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fob | focal length of surfaces 1 to 3 |  | 79.45 | mm | 0.32 | printed | printed with the table |
| foc | focal length of surfaces 4 to 12 |  | 11.35 | mm | 0.045 | printed | printed with the table |
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 7 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.71 dioptres of that.
- Field: the patent prints an apparent field of 48.82 degrees at the eye. Half of it divided by the
  magnification 7 gives 3.49 degrees in front of the telescope; it is calculated.
- The table was read by a program and not by a person.
