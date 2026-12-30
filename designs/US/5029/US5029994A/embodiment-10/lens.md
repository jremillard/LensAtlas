# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 10

- lens: US5029994A/embodiment-10
- source: US5029994A
- example: Embodiment 10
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
| 1 | 58.0406 | 7.5002 | 1.69680/56.49 |  |
| 2 | 201.1615 | 0.0001 | air |  |
| 3 | 40.3428 | 8.5484 | 1.49700/81.61 |  |
| 4 | 99.2018 | 0.0013 | air |  |
| 5 | 35.2327 | 9.4209 | 1.69680/56.49 |  |
| 6 | 40.5456 | 2.959 | air |  |
| 7 | 80.5657 | 1.8002 | 1.78470/26.22 |  |
| 8 | 21.1169 | 8.0101 | air |  |
| 9 | infinity | 8.193 | air | stop |
| 10 | -34.5773 | 3.3846 | 1.69895/30.12 |  |
| 11 | infinity | 4.7255 | gradient 1 |  |
| 12 | -62.9669 | 0.377 | air |  |
| 13 | 116.1256 | 4.4631 | 1.79952/42.24 |  |
| 14 | -58.3491 | 38.4032 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.646708 |
| 1 | 0.5876 | N01 | -2.09775E-03 |
| 1 | 0.5876 | N02 | -7.208E-04 |
| 1 | 0.5876 | N03 | 6.623E-04 |
| 1 | 0.5876 | N04 | 1.1078E-04 |
| 1 | 0.5876 | N05 | -2.6014E-05 |
| 1 | 0.4358 | N00 | 1.673679 |
| 1 | 0.4358 | N01 | -2.190625E-03 |
| 1 | 0.4358 | N02 | -7.5415E-04 |
| 1 | 0.4358 | N03 | 6.9235E-04 |
| 1 | 0.4358 | N04 | 1.15775E-04 |
| 1 | 0.4358 | N05 | -2.7189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 10 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints n1 of the d line as 0.14463 x 10^-2. The g line and the other embodiments with
  this glass have 10^-1, which gives the printed focal length and is used here.
- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 5 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table is for an object at infinity. For an object 850 mm away d9 is 11.719 and d12 is 1.490.
- The table was read by an AI from the text of the patent and traced before it was taken.
