# Endoscope objective, 4 elements

- lens: US4101196A/figure-4
- source: US4101196A
- example: Figure 4, for comparison
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope with ordinary glass. Olympus prints it to show how many
lenses are needed to do the work of one gradient rod and one lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.37 | 1.51633 / 64.15 | element 1 |
| 2 | 1.13 | 0.36 | air |  |
| 3 | -2.294 | 0.6 | 1.757 / 47.87 | element 2 |
| 4 | -0.816 | 0.2 | air |  |
| 5 | infinity | 0.35 | 1.84666 / 23.88 | element 3 |
| 6 | 1.13 | 0.61 | 1.788 / 47.49 | element 4 |
| 7 | -1.564 | 1.107918 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of FIG. 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
