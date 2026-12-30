# Two-element lens with one gradient-glass lens, example 4

- lens: US4755039A/example-4
- source: US4755039A
- example: Example 4
- type: camera lens
- elements: 2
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

A single lens of gradient glass and one ordinary lens do the work of the six lenses of a usual
normal lens. The gradient lens is behind, and its index changes with the distance from the axis.
From Canon.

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
| 1 | 1.2228 | 0.149 | 1.60311 |  |
| 2 | 15.1 | 0.297 | air |  |
| 3 | -0.3962 | 0.368 | gradient 1 |  |
| 4 | -1.8496 | 0.8684073 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -2.7086E+00 | 3.9709E+00 | -5.7961E+00 |
| 1 | 0.4358 | 1.77 | -2.7398E+00 | 3.9619E+00 | -5.8393E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text after the tables: "a focal distance is normalized to 1" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1.
- The patent also prints the indexes of the ordinary glasses at the g line (0.4358 um): 1.61539 for
  the first lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
