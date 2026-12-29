# Polar alignment scope with zoom, embodiment 2

- lens: US6930831B2/embodiment-2
- source: US6930831B2
- example: Embodiment 2, Table 2, in text.md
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
- Half field: 2.6 degrees.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

| position | d7 | d10 | d13 | half field (deg) |
|---|---|---|---|---|
| 1 | 51.09 | 45.25 | 40.54 | 2.6 |
| 2 | 34.67 | 48.39 | 53.82 | 1.9 |
| 3 | 20.48 | 38.5 | 77.9 | 1.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111 | 6 | 1.51633/64.1 |  |
| 2 | -77.48 | 2 | 1.62004/36.3 |  |
| 3 | -306.6 | 181.95 | air |  |
| 4 | infinity | 3 | 1.51633/64.1 | target plate with the scale for the pole star |
| 5 | infinity | 15.33 | air |  |
| 6 | infinity | 3.5 | 1.51633/64.1 | condenser of the relay |
| 7 | -39.088 | d7 | air |  |
| 8 | 46.901 | 5 | 1.58913/61.2 |  |
| 9 | -12.987 | 1.5 | 1.64769/33.8 |  |
| 10 | -44 | d10 | air |  |
| 11 | 44.2 | 6 | 1.48749/70.2 |  |
| 12 | -17.79 | 1.5 | 1.64769/33.8 |  |
| 13 | -53.554 | d13 | air |  |
| 14 | 646.382 | 1.5 | 1.84666/23.8 |  |
| 15 | 17.608 | 11 | 1.60311/60.7 |  |
| 16 | -24.079 | 0.3 | air |  |
| 17 | 21.649 | 6.5 | 1.51633/64.1 |  |
| 18 | -68 | 15 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo_fe | focal length of the objective (surfaces 1 to 3) divided by that of the eyepiece (from surface 14 on) |  | 8.9 |  | 0.03 | printed | Table 4, condition (1) |
| m2 | magnification of the second relay group (surfaces 8 to 10) | position 1 | -1.44 |  | 0.02 | printed | Table 4, condition (2) |
| m3 | magnification of the third relay group (surfaces 11 to 13) | position 1 | 0.54 |  | 0.015 | printed | Table 4, condition (3) |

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
