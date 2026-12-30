# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 9

- lens: US5029994A/embodiment-9
- source: US5029994A
- example: Embodiment 9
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
| 1 | 56.4895 | 8.1706 | 1.69680/56.49 |  |
| 2 | 168.0379 | 0.1 | air |  |
| 3 | 42.3007 | 9.1854 | 1.49700/81.61 |  |
| 4 | 104.1944 | 0.1 | air |  |
| 5 | 34.3681 | 9.3384 | 1.69680/56.49 |  |
| 6 | 39.7232 | 3.1999 | air |  |
| 7 | 86.996 | 1.8002 | 1.78470/26.22 |  |
| 8 | 21.2188 | 8.0149 | air |  |
| 9 | infinity | 6.9563 | air | stop |
| 10 | -33.6607 | 3.0561 | 1.69895/30.12 |  |
| 11 | 283.8177 | 0.586 | air |  |
| 12 | 134.8861 | 4.5522 | 1.79952/42.24 |  |
| 13 | -48.6875 | 0.1 | air |  |
| 14 | 108.0869 | 4.8194 | gradient 1 |  |
| 15 | -95.812 | 38.30745 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.68893 |
| 1 | 0.5876 | N01 | -1.4463E-02 |
| 1 | 0.5876 | N02 | -6.6868E-03 |
| 1 | 0.5876 | N03 | 3.6256E-03 |
| 1 | 0.5876 | N04 | -5.3957E-04 |
| 1 | 0.5876 | N05 | 2.6014E-05 |
| 1 | 0.4358 | N00 | 1.71781 |
| 1 | 0.4358 | N01 | -1.5116E-02 |
| 1 | 0.4358 | N02 | -6.9889E-03 |
| 1 | 0.4358 | N03 | 3.7894E-03 |
| 1 | 0.4358 | N04 | -5.6395E-04 |
| 1 | 0.4358 | N05 | 2.7189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 9 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves out the number in "a point of ... mm as measured toward the image side". Only 0
  mm gives the printed focal length (85.000 mm) and brings the axial rays together.
- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 0 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table is for an object at infinity. For an object 850 mm away d11 is 0.100 and d13 is 3.089.
- The table was read by an AI from the text of the patent and traced before it was taken.
