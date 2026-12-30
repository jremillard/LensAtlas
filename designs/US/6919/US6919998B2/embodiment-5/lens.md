# Telescope, 12 elements, angular magnification 7.98

- lens: US6919998B2/embodiment-5
- source: US6919998B2
- example: Numerical Embodiment 5 in text.md
- type: telescope
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope by Canon Kabushiki Kaisha from the patent "Observation optical system and observation
device". It has 12 elements with spherical surfaces only. The angular magnification is 7.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.918 | 2.75 | 1.51633 / 64.1 | element 1 |
| 2 | 65.558 | 1.67 | 1.6727 / 32.1 | element 2 |
| 3 | 33.165 | 2.5 | air |  |
| 4 | 40.687 | 2.9 | 1.51633 / 64.1 | element 3 |
| 5 | -259.733 | 52.01 | air |  |
| 6 | infinity | 16 | 1.56883 / 56.4 | element 4 |
| 7 | infinity | 16 | 1.56883 / 56.4 | element 5 |
| 8 | infinity | 16 | 1.56883 / 56.4 | element 6 |
| 9 | infinity | 16 | 1.56883 / 56.4 | element 7 |
| 10 | infinity | 7.74 | air |  |
| 11 | -7.683 | 1 | 1.84666 / 23.8 | element 8 |
| 12 | 140.592 | 6.35 | 1.60311 / 60.6 | element 9 |
| 13 | -10.156 | 0.5 | air |  |
| 14 | -67.812 | 4.1 | 1.713 / 53.9 | element 10 |
| 15 | -22.404 | 0.33 | air |  |
| 16 | 27.007 | 3.86 | 1.6968 / 55.5 | element 11 |
| 17 | -358.343 | 0.17 | air |  |
| 18 | 15.958 | 7.46 | 1.7725 / 49.6 | element 12 |
| 19 | 15 | 14.5 | air |  |
| 20 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo_f1 | focal length of surfaces 1 to 5 divided by that of surfaces 1 to 3 | table 1, printed with the minus sign taken out | -0.424 |  | 0.002 | printed | table 1 in text.md |
| fo_f2 | focal length of surfaces 1 to 5 divided by that of surfaces 4 and 5 | table 1 | 1.463 |  | 0.002 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: r3 is printed as 35.165. With it the light leaves 8 dioptres off parallel and
  the ratios of table 1 are 0.282 and 1.322; with 33.165 the light leaves parallel, and the ratios
  are the printed 0.424 and 1.463.
- The patent prints no magnification; the table gives the one in the title. The four blocks of glass
  are the prisms that turn the image, unfolded. The last space leads to the pupil of the eye.
- Ratios of focal lengths from table 1 (Fo/f1, Fo/f2, and the distance of the turning point divided
  by Fo) follow from the table; this checks the objective.
- With the printed numbers the light leaves with -0.5 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
