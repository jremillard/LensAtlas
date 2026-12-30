# Light spreading lens for the even illumination of printed circuit exposure

- lens: US5005959A/example-8
- source: US5005959A
- example: Example 8, table 6 in text.md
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
- Entrance pupil diameter 0.66.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.632 | 0.356 | 1.67125 |  |
| 2 | infinity | 0.1612 | air |  |
| 3 | infinity | 0.3559 | 1.67125 |  |
| 4 | -1.632 | 0.1343 | air |  |
| 5 | 0.6985 | 0.4567 | 1.67125 |  |
| 6 | 3.0289 | 0.1813 | air |  |
| 7 | -3.0289 | 0.4567 | 1.67125 |  |
| 8 | -0.6985 | -0.2954603 | air |  |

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
- The patent prints a "maximum view angle" of 34 degrees without saying if it is the half or the
  full angle.
- The effective aperture is a square with sides of 0.66. The circle has the same width.
- The table was read by an AI from the text of the patent and traced before it was taken.
