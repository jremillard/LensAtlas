# Light spreading lens for the even illumination of printed circuit exposure

- lens: US5005959A/example-4
- source: US5005959A
- example: Example 4, table 4 in text.md
- type: projector condenser
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens group of an exposure machine, by Dainippon Screen. It takes the nearly parallel light of a
lamp and spreads it, so that the tangent of the exit angle grows in proportion to the entrance
height. A large Fresnel lens then makes the light parallel again, and the sheet is lit evenly. All
lengths are for a focal length of 1. From the patent "Illumination system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the index is not printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 0.8.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.224 | 0.408 | 1.811 |  |
| 2 | -0.79 | 0.076 | 1.516 |  |
| 3 | 0.612 | 0.816 | 1.811 |  |
| 4 | 0.704 | 0.561 | 1.679 |  |
| 5 | -0.53 | -0.2592547 | air |  |

Materials are the index only.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture of a far point lies inside the lens, before the last surface, because the lens spreads
  the light. The last thickness is negative for that reason. It is calculated.
- The patent prints a "maximum view angle" of 30 degrees without saying if it is the half or the
  full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
