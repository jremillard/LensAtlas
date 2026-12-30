# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 7

- lens: US5029994A/embodiment-7
- source: US5029994A
- example: Embodiment 7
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
| 1 | 64.957 | 5.9986 | 1.61700/62.79 |  |
| 2 | 105.5869 | 0.0011 | air |  |
| 3 | 49.275 | 8.5002 | 1.61700/62.79 |  |
| 4 | 196.1504 | 0.0335 | air |  |
| 5 | 38.436 | 11.4284 | 1.75500/52.33 |  |
| 6 | 53.4111 | 2.4009 | air |  |
| 7 | 95.4691 | 4.1267 | 1.76182/26.52 |  |
| 8 | 22.2376 | 7.1 | air |  |
| 9 | infinity | 9.1272 | air | stop |
| 10 | -34.1757 | 4.0025 | gradient 1 |  |
| 11 | -206.4939 | 0.8481 | air |  |
| 12 | 153.1848 | 7.1866 | 1.83481/42.72 |  |
| 13 | -50.572 | 0.0108 | air |  |
| 14 | 4846.3611 | 5.1672 | 1.83481/42.72 |  |
| 15 | -130.7253 | 38.67607 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.69269 |
| 1 | 0.5876 | N01 | -1.5E-02 |
| 1 | 0.4358 | N00 | 1.71932 |
| 1 | 0.4358 | N01 | -1.56E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 1 | printed | heading of embodiment 7 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length comes out as 85.82 mm, 1 % above the printed 85. The printed ratio f_n/f =
  -0.7019 of the gradient lens comes out as -0.690. So a number of this lens is probably a little
  off, but several changes would repair it and none is proven. The table is kept as printed.
- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 3 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table was read by an AI from the text of the patent and traced before it was taken.
