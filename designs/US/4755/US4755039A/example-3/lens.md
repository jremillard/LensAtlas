# Camera lens of a gradient-glass lens and a cemented pair, example 3

- lens: US4755039A/example-3
- source: US4755039A
- example: Example 3
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 1.8
- half_field_deg: 23.0
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens of gradient glass and a cemented pair do the work of the six lenses of a usual normal
lens. The gradient lens is behind, and its index changes with the distance from the axis. From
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.217 | 0.063 | 1.7725 |  |
| 2 | 0.4854 | 0.15 | 1.6223 |  |
| 3 | infinity | 0.372 | air |  |
| 4 | -0.3994 | 0.437 | gradient 1 |  |
| 5 | -3.5679 | 0.8775499 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -2.6003E+00 | 3.6993E+00 | -5.0368E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text after the tables: "a focal distance is normalized to 1" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
