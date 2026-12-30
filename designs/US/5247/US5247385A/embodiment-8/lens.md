# Pair of cylinder lenses for a laser printer, 145 mm

- lens: US5247385A/embodiment-8
- source: US5247385A
- example: Embodiment 8, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Draws the laser beam into a thin line on the turning mirror of a laser printer. Two glasses keep the
line in place when the laser changes its color a little. By Ricoh.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 780 nm. The Abbe number is that of the d line.
- Toroid and cylinder: the radius cell gives the radius in the y-z plane (scan direction) and in the x-z plane.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 54.5, x: infinity | 5 | 1.63268 / 60.2 |  |
| 2 | infinity | 1.7 | air |  |
| 3 | y: -165.366, x: infinity | 5 | 1.82485 / 23.8 |  |
| 4 | infinity | 134.2435 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y |  | 145 | mm | 0.3 | printed | text (f = 145 mm) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All surfaces are cylinders or flat. They act in the direction across the scan, here y; in x the
  lens is a flat plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
