# Telescope, 11 elements, angular magnification 7.71

- lens: US6919998B2/embodiment-2
- source: US6919998B2
- example: Numerical Embodiment 2 in text.md
- type: telescope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope by Canon Kabushiki Kaisha from the patent "Observation optical system and observation
device". It has 11 elements with spherical surfaces only. The angular magnification is 7.71.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.012 | 2.97 | 1.51633 / 64.1 | element 1 |
| 2 | 62.298 | 1.8 | 1.6727 / 32.1 | element 2 |
| 3 | 35.458 | 2.7 | air |  |
| 4 | 42.466 | 3.13 | 1.51633 / 64.1 | element 3 |
| 5 | -354.948 | 52.34 | air |  |
| 6 | infinity | 16 | 1.56883 / 56.4 | element 4 |
| 7 | infinity | 16 | 1.56883 / 56.4 | element 5 |
| 8 | infinity | 16 | 1.56883 / 56.4 | element 6 |
| 9 | infinity | 16 | 1.56883 / 56.4 | element 7 |
| 10 | infinity | 3.71 | air |  |
| 11 | -10.149 | 6.56 | 1.713 / 53.9 | element 8 |
| 12 | -10.784 | 6.72 | air |  |
| 13 | -15.949 | 2.52 | 1.84666 / 23.8 | element 9 |
| 14 | 20.741 | 8.98 | 1.713 / 53.9 | element 10 |
| 15 | -13.426 | 7.18 | air |  |
| 16 | 19.745 | 3.39 | 1.6968 / 55.5 | element 11 |
| 17 | 1815.623 | 13.5 | air |  |
| 18 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo_f1 | focal length of surfaces 1 to 5 divided by that of surfaces 1 to 3 | table 1, printed with the minus sign taken out | -0.401 |  | 0.002 | printed | table 1 in text.md |
| fo_f2 | focal length of surfaces 1 to 5 divided by that of surfaces 4 and 5 | table 1 | 1.441 |  | 0.002 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no magnification; the table gives the one in the title. The four blocks of glass
  are the prisms that turn the image, unfolded. The last space leads to the pupil of the eye.
- Ratios of focal lengths from table 1 (Fo/f1, Fo/f2, and the distance of the turning point divided
  by Fo) follow from the table; this checks the objective.
- With the printed numbers the light leaves with 0.042 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
