# Zoom viewfinder, angular magnification 0.42 to 0.78

- lens: US6075645A/embodiment-3
- source: US6075645A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.42 to 0.78 times as large as
without it. The patent's title is "Real-image finder optical system". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d1 | d3 | d7 |
|---|---|---|---|---|
| 1 | 0.42 | 7 | 13.63 | 2.01 |
| 2 | 0.78 | 1.79 | 6.91 | 13.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | -15.11 | 1.5 | 1.49176 / 57.3 |  |
| 3 | 12.47 | d3 | air |  |
| 4 | 10.9 | 2.8 | 1.49176 / 57.3 |  |
| 5 | -7.16 | 0.2 | air |  |
| 6 | -6.81 | 1.5 | 1.58547 / 29.8 |  |
| 7 | -13.05 | d7 | air |  |
| 8 | 17.73 | 1.5 | 1.49176 / 57.3 |  |
| 9 | 15.65 | 11.7 | air |  |
| 10 | infinity | 1.5 | 1.58547 / 29.8 |  |
| 11 | 26.03 | 0.1 | air |  |
| 12 | 7.64 | 2.86 | 1.49176 / 57.3 |  |
| 13 | -55.77 | 5.31 | air |  |
| 14 | infinity | 3.5 | air |  |
| 15 | infinity | 22.96 | 1.5258 / 52.1 |  |
| 16 | infinity | 1.2 | air |  |
| 17 | 19.77 | 3.2 | 1.49176 / 57.3 |  |
| 18 | -12.43 | 1.2 | air |  |
| 19 | -10.65 | 1.5 | 1.58547 / 29.8 |  |
| 20 | -15.8 | 12 | air |  |
| 21 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.42 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.78 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.90 to -0.69 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.75 dioptres of that.
- The table was read by a program and not by a person.
