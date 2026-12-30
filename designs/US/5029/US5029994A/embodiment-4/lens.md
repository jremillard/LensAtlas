# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 4

- lens: US5029994A/embodiment-4
- source: US5029994A
- example: Embodiment 4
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
| 1 | 62.5586 | 7.2518 | 1.69680/56.49 |  |
| 2 | 125.2975 | 0.0011 | air |  |
| 3 | 44.5492 | 8.8889 | 1.49831/65.03 |  |
| 4 | 205.2609 | 0.0335 | air |  |
| 5 | 36.2846 | 10.7862 | 1.69680/56.49 |  |
| 6 | 50.5069 | 2.7997 | air |  |
| 7 | 106.3807 | 3.506 | 1.78472/25.68 |  |
| 8 | 21.2889 | 7.5217 | air |  |
| 9 | infinity | 8.23 | air | stop |
| 10 | -33.5298 | 4.7438 | 1.69895/30.12 |  |
| 11 | infinity | 3 | gradient 1 |  |
| 12 | -60.0975 | 0 | air |  |
| 13 | 105.2036 | 5.5668 | 1.79952/42.24 |  |
| 14 | -57.5176 | 38.20022 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.645867 |
| 1 | 0.5876 | N01 | 4.43049E-03 |
| 1 | 0.5876 | N02 | 3.8306E-03 |
| 1 | 0.5876 | N03 | 5.0798E-04 |
| 1 | 0.5876 | N04 | -1.4936E-04 |
| 1 | 0.5876 | N05 | -2.6014E-05 |
| 1 | 0.4358 | N00 | 1.672803 |
| 1 | 0.4358 | N01 | 4.630655E-03 |
| 1 | 0.4358 | N02 | 4.00343E-03 |
| 1 | 0.4358 | N03 | 5.3099E-04 |
| 1 | 0.4358 | N04 | -1.56115E-04 |
| 1 | 0.4358 | N05 | -2.7189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 4 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 3 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table is for an object at infinity. For an object 850 mm away d9 is 11.977 and d12 is 1.180.
- The table was read by an AI from the text of the patent and traced before it was taken.
