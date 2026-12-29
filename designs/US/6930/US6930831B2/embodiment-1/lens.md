# Polar alignment scope with zoom, embodiment 1

- lens: US6930831B2/embodiment-1
- source: US6930831B2
- example: Embodiment 1, Table 1, in text.md
- type: telescope
- elements: 10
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
- Half field: 2.7 degrees.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

| position | d7 | d10 | d13 | half field (deg) |
|---|---|---|---|---|
| 1 | 37.47 | 32.71 | 43.27 | 2.7 |
| 2 | 24.25 | 33.78 | 55.42 | 1.9 |
| 3 | 14.88 | 25.94 | 72.64 | 1.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.028 | 13.49 | 1.51633/64.1 |  |
| 2 | -78.691 | 1.9 | 1.62004/36.3 |  |
| 3 | -311.112 | 179.99 | air |  |
| 4 | infinity | 3 | 1.51633/64.1 | target plate with the scale for the pole star |
| 5 | infinity | 13.28 | air |  |
| 6 | infinity | 3.5 | 1.51633/64.1 | condenser of the relay |
| 7 | -38.933 | d7 | air |  |
| 8 | 45.799 | 4.16 | 1.58913/61.2 |  |
| 9 | -12 | 1.5 | 1.64769/33.8 |  |
| 10 | -44.916 | d10 | air |  |
| 11 | 32.762 | 6.27 | 1.51633/64.1 |  |
| 12 | -17 | 1.5 | 1.64769/33.8 |  |
| 13 | -55.408 | d13 | air |  |
| 14 | 1379.037 | 1.5 | 1.80518/25.4 |  |
| 15 | 17.303 | 11.83 | 1.51633/64.1 |  |
| 16 | -19.266 | 2.64 | air |  |
| 17 | 27.234 | 9.04 | 1.51633/64.1 |  |
| 18 | -38.224 | 15 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo_fe | focal length of the objective (surfaces 1 to 3) divided by that of the eyepiece (from surface 14 on) |  | 8.88 |  | 0.03 | printed | Table 4, condition (1) |
| m2 | magnification of the second relay group (surfaces 8 to 10) | position 1 | -3.24 |  | 0.2 | printed | Table 4, condition (2) |
| m3 | magnification of the third relay group (surfaces 11 to 13) | position 1 | 0.25 |  | 0.015 | printed | Table 4, condition (3) |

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
- The magnification of the second relay group is calculated as -3.41 (printed -3.24) and that of the
  third as 0.239 (printed 0.25); together they agree within 1 %. The patent seems to have used a
  slightly different place for the first image.
- The table was read by an AI from the text of the patent and traced before it was taken.
