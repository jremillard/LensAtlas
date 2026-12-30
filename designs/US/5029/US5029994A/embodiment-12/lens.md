# 85 mm F/1.4 lens with one lens graded along the axis, embodiment 12

- lens: US5029994A/embodiment-12
- source: US5029994A
- example: Embodiment 12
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
| 1 | 78.2023 | 6.0285 | 1.72916/54.68 |  |
| 2 | 357.3543 | 0.1 | air |  |
| 3 | 48.2307 | 8.4574 | 1.43425/95.00 |  |
| 4 | 95.0333 | 0.1 | air |  |
| 5 | 35.7774 | 10.4312 | 1.69680/56.49 |  |
| 6 | 44.1317 | 2.6495 | air |  |
| 7 | 64.346 | 6.1577 | 1.80518/25.43 |  |
| 8 | 21.6977 | 7.007 | air |  |
| 9 | infinity | 6.6909 | air | stop |
| 10 | -33.6823 | 2.4216 | 1.61340/43.84 |  |
| 11 | 35.9752 | 7.4944 | 1.72916/54.68 |  |
| 12 | -66.5591 | 1.544 | air |  |
| 13 | 3040.272 | 3.6 | 1.69680/56.49 |  |
| 14 | -83.0358 | 0.18 | air |  |
| 15 | 190.1413 | 3.6 | gradient 1 |  |
| 16 | -135.9356 | 38.71733 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.635869 |
| 1 | 0.5876 | N01 | 1.2441E-02 |
| 1 | 0.4358 | N00 | 1.659421 |
| 1 | 0.4358 | N01 | 1.3729E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.5 | printed | heading of embodiment 12 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives n(x) = n0 + n1 x + n2 x^2 and so on along the axis, with x = 0 at a point 1 mm to
  the right of the front vertex of the gradient lens. The coefficients here are the same polynomial
  written for z = 0 at that vertex.
- The table is for an object at infinity. For an object 850 mm away d12 is 0.814 and d14 is 4.494.
- The table was read by an AI from the text of the patent and traced before it was taken.
