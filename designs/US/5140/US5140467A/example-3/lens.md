# Zoom telescope or binocular, 6.0 to 11.8 times

- lens: US5140467A/example-3
- source: US5140467A
- example: Example 3, in text.md
- type: telescope
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope for one eye or half of a binocular whose magnification can be changed. By Asahi Optical
(Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

| position | d7 | d9 | d14 | half field (deg) |
|---|---|---|---|---|
| 1 | 12.35 | 9.55 | 12.51 | 2.67 |
| 2 | 5.78 | 21.55 | 7.07 | 1.94 |
| 3 | 2.75 | 30.82 | 0.84 | 1.58 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.573 | 5.24 | 1.51633 / 64.1 |  |
| 2 | -33.768 | 1.52 | 1.62004 / 36.3 |  |
| 3 | -95.352 | 28.57 | air |  |
| 4 | infinity | 32.38 | 1.56883 / 56.3 |  |
| 5 | infinity | 1.91 | air |  |
| 6 | infinity | 28.57 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -160.979 | 1.24 | 1.492 / 54.7 |  |
| 9 | 14.802 | d9 | air |  |
| 10 | -63.592 | 1.24 | 1.80518 / 25.4 |  |
| 11 | 14.263 | 6.57 | 1.71300 / 53.8 |  |
| 12 | -17.104 | 0.38 | air |  |
| 13 | 50.774 | 3.52 | 1.492 / 57.4 |  |
| 14 | -27.452 | d14 | air |  |
| 15 | 24.422 | 2.67 | 1.51633 / 64.1 |  |
| 16 | 186.044 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of surfaces 1 to 9 | position 1 | 100 | mm | 0.3 | printed | Example 3 (f_o) |
| f_eyepiece_1 | focal length of surfaces 10 to 16 | position 1 | 16.66 | mm | 0.067 | printed | Example 3 (f_e) |
| f_objective_2 | focal length of surfaces 1 to 9 | position 2 | 136.95 | mm | 0.411 | printed | Example 3 (f_o) |
| f_eyepiece_2 | focal length of surfaces 10 to 16 | position 2 | 15.28 | mm | 0.061 | printed | Example 3 (f_e) |
| f_objective_3 | focal length of surfaces 1 to 9 | position 3 | 165.18 | mm | 0.496 | printed | Example 3 (f_o) |
| f_eyepiece_3 | focal length of surfaces 10 to 16 | position 3 | 13.96 | mm | 0.056 | printed | Example 3 (f_e) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light enters parallel and leaves parallel for the eye. The prisms that turn the image upright are
  drawn out as two flat glass blocks. The first nine surfaces are the objective, the rest is the
  eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
