# Two-lens camera lens, both of gradient glass, embodiment 27

- lens: US4762403A/embodiment-27
- source: US4762403A
- example: Embodiment 27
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
the work of the six or seven lenses of a usual normal lens. Both lenses have an index that falls
with the distance from the axis. From Canon.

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
| 1 | 4.0433 | 0.283 | gradient 1 |  |
| 2 | 1.5607 | 0.332 | air |  |
| 3 | -0.5659 | 0.498 | gradient 2 |  |
| 4 | -3.1989 | 0.6730064 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -1.3526E+00 | 8.667E-01 | -5.778E-01 |
| 1 | 0.4358 | 1.615 | -1.377E+00 | 8.732E-01 | -6.251E-01 |
| 2 | 0.5876 | 1.77 | -1.7727E+00 | 1.7644E+00 | -7.859E-01 |
| 2 | 0.4358 | 1.795 | -1.7944E+00 | 1.7523E+00 | -6.996E-01 |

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
- The table prints the radius of surface 1 as 1.0433, which makes the focal length 0.898. The
  third-order spherical aberration of the whole lens is printed too, 0.112. With 4.0433 the focal
  length is 1.0008 and this value 0.117, so 4.0433 is used. No other change of one digit does it.
- The table was read by an AI from the text of the patent and traced before it was taken.
