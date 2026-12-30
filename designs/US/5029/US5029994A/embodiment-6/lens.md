# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 6

- lens: US5029994A/embodiment-6
- source: US5029994A
- example: Embodiment 6
- type: telephoto lens
- elements: 8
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
| 1 | 60.1726 | 7.2158 | 1.69680/56.49 |  |
| 2 | 138.6065 | 0.0011 | air |  |
| 3 | 44.7217 | 8.889 | 1.56873/63.16 |  |
| 4 | 161.9916 | 0.0335 | air |  |
| 5 | 37.2794 | 9.9964 | 1.69680/56.49 |  |
| 6 | 43.4424 | 3.05 | air |  |
| 7 | 113.178 | 3.0046 | 1.78472/25.68 |  |
| 8 | 21.8345 | 7.8875 | air |  |
| 9 | infinity | 8.8232 | air | stop |
| 10 | -30.9772 | 2 | 1.69895/30.12 |  |
| 11 | infinity | 3.2578 | gradient 1 |  |
| 12 | -60.9715 | 0.0014 | air |  |
| 13 | 149.0385 | 5.0038 | 1.79952/42.24 |  |
| 14 | -61.5843 | 0.0025 | air |  |
| 15 | -149.3137 | 4.3094 | 1.79952/42.24 |  |
| 16 | -69.3762 | 38.07154 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.644845 |
| 1 | 0.5876 | N01 | 2.218566E-03 |
| 1 | 0.5876 | N02 | 3.279807E-03 |
| 1 | 0.5876 | N03 | 6.681869E-04 |
| 1 | 0.5876 | N04 | -1.090383E-04 |
| 1 | 0.5876 | N05 | -2.6014E-05 |
| 1 | 0.4358 | N00 | 1.671735 |
| 1 | 0.4358 | N01 | 2.318961E-03 |
| 1 | 0.4358 | N02 | 3.427693E-03 |
| 1 | 0.4358 | N03 | 6.98444E-04 |
| 1 | 0.4358 | N04 | -1.139721E-04 |
| 1 | 0.4358 | N05 | -2.7189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 6 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints n3 of the g line as +0.37894 x 10^-2. The d line and the other embodiments with
  this glass have a minus sign, which is used here.
- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 3.31 mm
  to the right of the front vertex of the gradient lens. The coefficients here are the same
  polynomial written for z = 0 at that vertex.
- The table was read by an AI from the text of the patent and traced before it was taken.
