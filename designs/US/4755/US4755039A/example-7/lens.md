# Camera lens of a gradient-glass lens and a cemented pair, example 7

- lens: US4755039A/example-7
- source: US4755039A
- example: Example 7
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens of gradient glass and a cemented pair do the work of the six lenses of a usual normal
lens. The gradient lens is in front, and its index changes with the distance from the axis. From
Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5479 | 0.337 | gradient 1 |  |
| 2 | 0.2738 | 0.261 | air |  |
| 3 | 2.5968 | 0.088 | 1.80518 |  |
| 4 | 1.0144 | 0.288 | 1.60311 |  |
| 5 | -0.655 | 0.4035949 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -3.5013E+00 | 6.0999E+00 | -1.04683E+01 |
| 1 | 0.4358 | 1.82 | -3.5586E+00 | 6.1315E+00 | -9.6043E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text after the tables: "a focal distance is normalized to 1" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1.
- The patent also prints the indexes of the ordinary glasses at the g line (0.4358 um): 1.84706 and
  1.61539 for the second and third lens.
- The text gives F/1.8 and a half field of 23 degrees for examples 1 to 4 only. At F/1.8 the
  outermost rays would miss surface 2 here; F/2 works.
- The table was read by an AI from the text of the patent and traced before it was taken.
