# Two-lens camera lens, both of gradient glass, embodiment 31

- lens: US4762403A/embodiment-31
- source: US4762403A
- example: Embodiment 31
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 1.8
- half_field_deg: 23.0
- wavelength_um: 0.5876
- reading: AI

## Description

Two single lenses, both of gradient glass whose index changes with the distance from the axis, do
the work of the six or seven lenses of a usual normal lens. One or two surfaces are flat, which
makes the lenses easier to grind. From Canon.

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
| 1 | infinity | 0.379 | gradient 1 |  |
| 2 | 1.0584 | 0.299 | air |  |
| 3 | -0.7435 | 0.5 | gradient 2 |  |
| 4 | -4.1148 | 0.6278713 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -1.4556E+00 | 1.7567E+00 | -1.4329E+00 |
| 1 | 0.4358 | 1.69 | -1.4856E+00 | 1.7525E+00 | -1.2052E+00 |
| 2 | 0.5876 | 1.74 | -1.5737E+00 | 1.4044E+00 | -5.212E-01 |
| 2 | 0.4358 | 1.76 | -1.5882E+00 | 1.4217E+00 | -5.389E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text before the table: focal length 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
