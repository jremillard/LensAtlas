# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 5

- lens: US5029994A/embodiment-5
- source: US5029994A
- example: Embodiment 5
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
| 1 | 58.0584 | 8.5034 | 1.61700/62.79 |  |
| 2 | 210.5386 | 0.0011 | air |  |
| 3 | 50.2351 | 7.877 | 1.49700/81.61 |  |
| 4 | 76.7851 | 0.0335 | air |  |
| 5 | 40.3027 | 13.7863 | 1.75500/52.33 |  |
| 6 | 58.2821 | 3.23 | air |  |
| 7 | 127.4093 | 3.0008 | 1.80518/25.43 |  |
| 8 | 23.3055 | 7.5002 | air |  |
| 9 | infinity | 7.0633 | air | stop |
| 10 | -40.3072 | 3.6279 | gradient 1 |  |
| 11 | -75.6121 | 0 | air |  |
| 12 | 89.1699 | 3.1396 | 1.74077/27.79 |  |
| 13 | 89.5073 | 4.943 | 1.88300/40.78 |  |
| 14 | -69.3673 | 38.19979 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.644636 |
| 1 | 0.5876 | N01 | -1.2394E-03 |
| 1 | 0.5876 | N02 | 1.67064E-03 |
| 1 | 0.5876 | N03 | 8.4528E-04 |
| 1 | 0.5876 | N04 | -1.929E-05 |
| 1 | 0.5876 | N05 | -2.6014E-05 |
| 1 | 0.4358 | N00 | 1.671516 |
| 1 | 0.4358 | N01 | -1.29472E-03 |
| 1 | 0.4358 | N02 | 1.74566E-03 |
| 1 | 0.4358 | N03 | 8.8356E-04 |
| 1 | 0.4358 | N04 | -2.017E-05 |
| 1 | 0.4358 | N05 | -2.7189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 5 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 4 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table was read by an AI from the text of the patent and traced before it was taken.
