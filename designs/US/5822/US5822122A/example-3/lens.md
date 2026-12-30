# Image stabilizer in front of a camera lens, two weak lenses that cancel each other

- lens: US5822122A/example-3
- source: US5822122A
- example: Example 3, tables 5 and 6 in text.md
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
| 1 | -12520.03 | 3 | 1.6968 / 55.5 | fixed lens, LAL14 |
| 2 | 454.22 | 0.5 | air |  |
| 3 | 454.22 | 10.89 | 1.49194 / 56.1 | moving lens, PMMA |
| 4 | -977 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f2 | focal length of the moving lens | surfaces 3 and 4 | 631.9 | mm | 2.53 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two lenses together have no power (afocal), as the text says: the table gives a focal length
  of 43 km.
- A turn of 0.985 degrees moves the lens by 7.81 mm and the picture by 1.5 mm (with the 120 mm
  lens).
- The table was read by an AI from the text of the patent and traced before it was taken.
