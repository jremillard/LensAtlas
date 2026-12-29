# Polar alignment scope with zoom, embodiment 3

- lens: US6930831B2/embodiment-3
- source: US6930831B2
- example: Embodiment 3, Table 3, in text.md
- type: telescope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom telescope inside the axis of an astronomical telescope mount, by Pentax. It is used to
point the axis at the pole star. Objective, relay with two moving groups that turns the picture
upright, and eyepiece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 2.6 degrees.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

| position | d7 | d10 | d13 | half field (deg) |
|---|---|---|---|---|
| 1 | 46.14 | 38.11 | 42.89 | 2.6 |
| 2 | 31.75 | 39.1 | 56.3 | 1.9 |
| 3 | 20.31 | 29.54 | 77.69 | 1.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.216 | 6 | 1.51633/64.1 |  |
| 2 | -76.421 | 2 | 1.62004/36.3 |  |
| 3 | -305.975 | 175.4 | air |  |
| 4 | infinity | 3 | 1.51633/64.1 | target plate with the scale for the pole star |
| 5 | infinity | 17.96 | air |  |
| 6 | infinity | 3.5 | 1.51633/64.1 | condenser of the relay |
| 7 | -37.062 | d7 | air |  |
| 8 | 47.418 | 5 | 1.58913/61.2 |  |
| 9 | -12.985 | 1.5 | 1.64769/33.8 |  |
| 10 | -43.188 | d10 | air |  |
| 11 | 37.592 | 6.5 | 1.48749/70.2 |  |
| 12 | -17.782 | 1.5 | 1.64769/33.8 |  |
| 13 | -59.81 | d13 | air |  |
| 14 | 176.829 | 1.5 | 1.84666/23.8 |  |
| 15 | 17.604 | 11 | 1.48749/70.2 |  |
| 16 | -19.643 | 0.3 | air |  |
| 17 | 27.621 | 10 | 1.51633/64.1 |  |
| 18 | -34.817 | 1.5 | 1.80518/25.4 |  |
| 19 | -33.602 | 15 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo_fe | focal length of the objective (surfaces 1 to 3) divided by that of the eyepiece (from surface 14 on) |  | 8.59 |  | 0.03 | printed | Table 4, condition (1) |
| m2 | magnification of the second relay group (surfaces 8 to 10) | position 1 | -1.86 |  | 0.02 | printed | Table 4, condition (2) |
| m3 | magnification of the third relay group (surfaces 11 to 13) | position 1 | 0.44 |  | 0.015 | printed | Table 4, condition (3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In all three positions the light leaves as if it came from a point about 0.95 m in front of the
  eye (about -1 diopter), which is comfortable for an eyepiece. That the distance stays the same
  over the zoom range confirms the table.
- The patent calls W the half field; it is given for the three positions from low to high
  magnification.
- Surfaces 4 and 5 are the plate at the first image; it carries the scale on which the pole star is
  placed.
- The patent does not say where the diaphragm is, nor the diameter of the objective.
- The table was read by an AI from the text of the patent and traced before it was taken.
