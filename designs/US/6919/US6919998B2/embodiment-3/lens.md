# Telescope, 11 elements, angular magnification 7.67

- lens: US6919998B2/embodiment-3
- source: US6919998B2
- example: Numerical Embodiment 3 in text.md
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
device". It has 11 elements with spherical surfaces only. The angular magnification is 7.67.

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
| 1 | 47.819 | 3.3 | 1.51633 / 64.1 | element 1 |
| 2 | 71.93 | 2 | 1.6727 / 32.1 | element 2 |
| 3 | 39.989 | 3 | air |  |
| 4 | 49.519 | 2.9 | 1.51633 / 64.1 | element 3 |
| 5 | -339.56 | 58.19 | air |  |
| 6 | infinity | 17.5 | 1.56883 / 56.4 | element 4 |
| 7 | infinity | 20.25 | 1.56883 / 56.4 | element 5 |
| 8 | infinity | 20.25 | 1.56883 / 56.4 | element 6 |
| 9 | infinity | 17.5 | 1.56883 / 56.4 | element 7 |
| 10 | infinity | 15.02 | air |  |
| 11 | -16.613 | 1.2 | 1.84666 / 23.8 | element 8 |
| 12 | 20.236 | 8.31 | 1.7725 / 49.6 | element 9 |
| 13 | -16.45 | 1 | air |  |
| 14 | 30.821 | 4.09 | 1.7725 / 49.6 | element 10 |
| 15 | -138.382 | 4.51 | air |  |
| 16 | 17.191 | 2.7 | 1.7725 / 49.6 | element 11 |
| 17 | 26 | 14.5 | air |  |
| 18 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo_f1 | focal length of surfaces 1 to 5 divided by that of surfaces 1 to 3 | table 1, printed with the minus sign taken out | -0.39 |  | 0.002 | printed | table 1 in text.md |
| fo_f2 | focal length of surfaces 1 to 5 divided by that of surfaces 4 and 5 | table 1 | 1.43 |  | 0.002 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no magnification; the table gives the one in the title. The four blocks of glass
  are the prisms that turn the image, unfolded. The last space leads to the pupil of the eye.
- Ratios of focal lengths from table 1 (Fo/f1, Fo/f2, and the distance of the turning point divided
  by Fo) follow from the table; this checks the objective.
- With the printed numbers the light leaves with -0.033 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
