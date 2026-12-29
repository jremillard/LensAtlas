# Projection lens for three liquid crystal panels, with a prism behind it

- lens: US4981352A/table-1
- source: US4981352A
- example: Table 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video projector with three small liquid crystal panels, for red, green and blue, by
Asahi (Pentax). A color prism joins the three pictures. Its side towards the lens is slightly
hollow, so that reflections do not come back as ghost pictures. The table runs from the screen to
the panels, for a focal length of 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.44 | 0.025 | 1.80518 / 25.4 |  |
| 2 | -1.25 | 0.143 | air |  |
| 3 | -1.01 | 0.044 | 1.7495 / 35.3 |  |
| 4 | 1.01 | 0.219 | air |  |
| 5 | -0.38 | 0.04 | 1.80518 / 25.4 |  |
| 6 | -2.89 | 0.203 | 1.60311 / 60.7 |  |
| 7 | -0.47 | 0.006 | air |  |
| 8 | -3.56 | 0.199 | 1.51633 / 64.1 |  |
| 9 | -0.75 | 0.006 | air |  |
| 10 | -38.7 | 0.207 | 1.51633 / 64.1 |  |
| 11 | -1.01 | 0.006 | air |  |
| 12 | 2.28 | 0.178 | 1.51633 / 64.1 |  |
| 13 | -2.28 | 0.087 | air |  |
| 14 | -1.5 | 1.05 | 1.51633 / 64.1 | color prism with a hollow side |
| 15 | infinity | 0.3451278 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.025 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radii are printed with only two or three digits, for example -0.38. That explains why the
  calculated focal length is 0.979.
- The magnification of 15.5 is given for the curves of the patent. The screen distance is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
