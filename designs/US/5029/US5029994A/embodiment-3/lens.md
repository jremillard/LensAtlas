# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 3

- lens: US5029994A/embodiment-3
- source: US5029994A
- example: Embodiment 3
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.0
- f_number: 1.4
- half_field_deg: 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A fast short telephoto lens for the 35 mm format, of the Gauss type. The index of one lens behind
the stop changes along the axis. That acts like an aspheric surface at its curved faces and reduces
the spherical aberration. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.25 degrees.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.5293 | 5.5 | 1.61700/62.79 |  |
| 2 | 158.0158 | 0.0011 | air |  |
| 3 | 51.7123 | 8 | 1.49700/81.61 |  |
| 4 | 211.2927 | 0.0335 | air |  |
| 5 | 38.3171 | 12.7786 | 1.75500/52.33 |  |
| 6 | 49.5497 | 2.3803 | air |  |
| 7 | 89.2058 | 4.8292 | 1.76182/26.52 |  |
| 8 | 21.6109 | 7.0023 | air |  |
| 9 | infinity | 8.5622 | air | stop |
| 10 | -33.1898 | 1.7959 | gradient 1 |  |
| 11 | -53.8823 | 6.0769 | 1.61484/51.17 |  |
| 12 | -53.8675 | 0.0852 | air |  |
| 13 | 115.311 | 7.3276 | 1.77250/49.66 |  |
| 14 | -54.2703 | 38.11277 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.73393 |
| 1 | 0.5876 | N01 | -1.5E-02 |
| 1 | 0.4358 | N00 | 1.76461 |
| 1 | 0.4358 | N01 | -1.56E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 3 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 3 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table was read by an AI from the text of the patent and traced before it was taken.
