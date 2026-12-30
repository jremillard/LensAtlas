# Two-lens optical disc objective with a gradient along the axis, NA 0.5, embodiment 2

- lens: US5050970A/embodiment-2
- source: US5050970A
- example: Embodiment 2
- type: optical disc lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

An objective for an optical disc player, with two lenses that have only spherical and flat surfaces.
The index of the first lens changes along the axis near its curved surface, which corrects the
spherical aberration as an asphere would. It takes the light straight from the laser. From Nippon
Sheet Glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at a distance of 13.182 from surface 1.
- Stop: surface 1. The patent puts the aperture stop in front of the first lens, without a distance.
- Aperture: numerical aperture 0.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.6 | aperture stop is in front of it |
| 2 | infinity | 0.4 | gradient 1 | plane where the gradient begins |
| 3 | -5.555 | 2.743 | air |  |
| 4 | 3.521 | 2.067 | 1.77537 |  |
| 5 | infinity | 1.498 | air |  |
| 6 | infinity | 1.23 | 1.53 | disc |

Materials are the index at the wavelength of the laser (0.78 um), or a gradient glass of the table
below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.78 | N00 | 1.6 |
| 1 | 0.78 | N01 | 2.876E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 1.23 | mm | 0.02 | printed | table 1: thickness of the disc |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first lens is graded only near one of its surfaces. The patent gives the index piece by piece,
  so the lens is divided here by planes that do not bend the light. Surface numbers are therefore
  higher than in the patent.
- The gradient lies next to the curved rear surface of the first lens, and the patent counts the
  distance from there. Here it is counted from the plane, so the slope has the other sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
