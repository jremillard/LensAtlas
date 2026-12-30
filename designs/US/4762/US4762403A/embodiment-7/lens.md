# Two-lens camera lens, both of gradient glass, embodiment 7

- lens: US4762403A/embodiment-7
- source: US4762403A
- example: Embodiment 7
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 1.4
- half_field_deg: 24.0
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5213 | 0.448 | gradient 1 |  |
| 2 | -5.0565 | 0.408 | air |  |
| 3 | -0.4451 | 0.485 | gradient 2 |  |
| 4 | 5.7967 | 0.7373714 | air |  |

Materials are the index at the d line, or a gradient glass of the table below. The patent prints no
Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | 3.163E-01 | 5.06E-01 | 2.856E-01 |
| 2 | 0.5876 | 1.75 | -2.6139E+00 | 4.472E+00 | -6.0611E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text before the table: focal length 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1.
- The table prints N3 of the first lens as 3.2856. The third-order spherical aberration of the whole
  lens is printed too, 0.133. The table gives 0.113 and the light does not come together at F/1.4.
  With 0.2856 it is 0.132 and all rays meet, so this is used. 0.32856 would do nearly as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
