# Fast normal lens with a gradient along the axis, f = 52 mm, F/1.2, example 3

- lens: US4702568A/example-3
- source: US4702568A
- example: Example 3
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.0
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A standard lens for a 35 mm camera, very fast, with seven lenses in six groups. The index of the
third lens rises along the axis. This corrects spherical aberration and coma at the edge of the
opening, for which other lenses need an asphere. From Asahi (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.47 | 5.588 | 1.67000/57.4 |  |
| 2 | 2291.832 | 0.1 | air |  |
| 3 | 38.205 | 7.628 | 1.72916/54.7 |  |
| 4 | 59.676 | 2.323 | air |  |
| 5 | 154.129 | 1.8 | gradient 1 |  |
| 6 | 22.505 | 15.055 | air |  |
| 7 | -21.262 | 1.8 | 1.84666/23.9 |  |
| 8 | 64.319 | 10.747 | 1.88300/40.8 |  |
| 9 | -33.417 | 0.1 | air |  |
| 10 | -267.629 | 4.217 | 1.88300/40.8 |  |
| 11 | -56.847 | 0.1 | air |  |
| 12 | 141.815 | 4.616 | 1.88300/40.8 |  |
| 13 | -188.313 | 39.70481 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.51602 |
| 1 | 0.5876 | N01 | 3.54738E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52 | mm | 0.208 | printed | heading of example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The gradient glass is printed as the index of a reference glass, 1.51602/56.8, plus a series in
  the distance from the front vertex. The patent gives it for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
