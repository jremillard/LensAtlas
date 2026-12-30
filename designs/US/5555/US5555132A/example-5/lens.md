# Wide-angle converter for a zoom lens, 0.82 times

- lens: US5555132A/example-5
- source: US5555132A
- example: Example 5 in text.md
- type: converter lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A front converter of two lenses from Matsushita that shortens the focal length of a zoom lens to
0.82 of its value. Light from a distant object leaves it parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.551 | 1.5 | 1.638539 / 55.4 | element 1 |
| 2 | 36.747 | 6.23 | air |  |
| 3 | 46.864 | 5.1 | 1.522491 / 59.8 | element 2 |
| 4 | -46.864 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.82 |  | 0.005 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the zoom lens behind it is not printed; the light between them is parallel, so it
  hardly matters.
- The table was read by an AI from the text of the patent and traced before it was taken.
