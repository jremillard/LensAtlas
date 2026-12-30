# Image stabilizer in front of a camera lens, two weak lenses that cancel each other

- lens: US5822122A/example-2
- source: US5822122A
- example: Example 2, tables 3 and 4 in text.md
- type: image stabilizer
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment by Sony that keeps the picture still when the camera shakes. Two lenses of opposite
power sit close together. The second, of light plastic, turns about the center of the round faces
between them, and the picture moves sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at the d line, as printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 60. The patent tests it with a perfect lens of 120 mm, F/2, behind it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last thickness is 0.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1473.74 | 3 | 1.60738 / 56.8 | fixed lens, BSM2 |
| 2 | 333.44 | 0.5 | air |  |
| 3 | 333.44 | 8.7 | 1.49194 / 56.1 | moving lens, PMMA |
| 4 | -654 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f2 | focal length of the moving lens | surfaces 3 and 4 | 450.2 | mm | 1.8 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two lenses together have no power (afocal), as the text says: the table gives a focal length
  of 49 km.
- A turn of 0.955 degrees moves the lens by 5.56 mm and the picture by 1.5 mm (with the 120 mm
  lens).
- The table was read by an AI from the text of the patent and traced before it was taken.
