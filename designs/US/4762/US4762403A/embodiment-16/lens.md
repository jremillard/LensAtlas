# Two-lens camera lens, both of gradient glass, embodiment 16

- lens: US4762403A/embodiment-16
- source: US4762403A
- example: Embodiment 16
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
the work of the six or seven lenses of a usual normal lens. The rear lens is thick and the front
lens is a meniscus. From Canon.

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
| 1 | 2.255 | 0.259 | gradient 1 |  |
| 2 | 1.2799 | 0.386 | air |  |
| 3 | -0.6246 | 0.472 | gradient 2 |  |
| 4 | infinity | 0.5795206 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.71 | -1.486E+00 | 6.691E-01 | -2.504E-01 |
| 1 | 0.4358 | 1.73 | -1.5067E+00 | 7.047E-01 | -4.665E-01 |
| 2 | 0.5876 | 1.76 | -2.0479E+00 | 2.8684E+00 | -2.1711E+00 |
| 2 | 0.4358 | 1.78 | -2.0735E+00 | 2.8938E+00 | -2.1849E+00 |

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
