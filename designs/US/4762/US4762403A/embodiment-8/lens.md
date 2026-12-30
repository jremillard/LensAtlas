# Two-lens camera lens, both of gradient glass, embodiment 8

- lens: US4762403A/embodiment-8
- source: US4762403A
- example: Embodiment 8
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

Two single lenses, both of gradient glass whose index changes with the distance from the axis, do
the work of the six or seven lenses of a usual normal lens. The front lens has a rising index and
works against the surfaces of the rear lens. From Canon.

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
| 1 | 2.0721 | 0.378 | gradient 1 |  |
| 2 | -4.469 | 0.312 | air |  |
| 3 | -0.4141 | 0.37 | gradient 2 |  |
| 4 | -2.6102 | 0.8499491 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | 1.759E-01 | 5.414E-01 | -3.3E-01 |
| 1 | 0.4358 | 1.77 | 1.856E-01 | 5.485E-01 | -3.983E-01 |
| 2 | 0.5876 | 1.75 | -2.8749E+00 | 4.5804E+00 | -5.8245E+00 |
| 2 | 0.4358 | 1.77 | -2.9112E+00 | 4.6118E+00 | -5.9456E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text before the table: focal length 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1.
- The text does not give the F-number and the field of this embodiment. Its neighbors have F/1.4 to
  F/1.8 and a half field of 24 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
