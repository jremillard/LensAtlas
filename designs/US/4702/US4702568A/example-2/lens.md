# Fast normal lens with a gradient along the axis, f = 52 mm, F/1.2, example 2

- lens: US4702568A/example-2
- source: US4702568A
- example: Example 2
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
| 1 | 63.556 | 4.66 | 1.81600/46.6 |  |
| 2 | 721.256 | 0.1 | air |  |
| 3 | 33.801 | 6.05 | 1.83481/42.7 |  |
| 4 | 54.152 | 2.636 | air |  |
| 5 | 87.879 | 2.4 | gradient 1 |  |
| 6 | 22.007 | 14.845 | air |  |
| 7 | -21.699 | 1.8 | 1.80518/25.4 |  |
| 8 | 54.92 | 10.775 | 1.83481/42.7 |  |
| 9 | -34.392 | 0.1 | air |  |
| 10 | -319.325 | 4.202 | 1.88300/40.8 |  |
| 11 | -57.62 | 0.1 | air |  |
| 12 | 180.128 | 3.441 | 1.88300/40.8 |  |
| 13 | -147.351 | 39.31962 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.64769 |
| 1 | 0.5876 | N01 | 3.00008E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52 | mm | 0.208 | printed | heading of example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The gradient glass is printed as the index of a reference glass, 1.64769/33.8, plus a series in
  the distance from the front vertex. The patent gives it for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
