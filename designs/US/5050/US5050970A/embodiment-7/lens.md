# Two-lens optical disc objective with a gradient along the axis, NA 0.611, embodiment 7

- lens: US5050970A/embodiment-7
- source: US5050970A
- example: Embodiment 7
- type: optical disc lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.089
- numerical_aperture: 0.611
- wavelength_um: 0.6328
- reading: AI

## Description

An objective for an optical disc player, with two lenses that have only spherical and flat surfaces.
The index of the first lens changes along the axis near its curved surface, which corrects the
spherical aberration as an asphere would. It needs parallel light. From Nippon Sheet Glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 1. The patent puts the aperture stop in front of the first lens, without a distance.
- Aperture: numerical aperture 0.611.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.098 | 0.75 | gradient 1 | aperture stop is in front of it |
| 2 | infinity | 0.6 | 1.59222 | plane where the first gradient ends |
| 3 | infinity | 0.15 | gradient 2 | plane where the second gradient begins |
| 4 | infinity | 0.1 | air |  |
| 5 | 2.806 | 1.653 | 1.79883 |  |
| 6 | 4.544 | 1.61 | air |  |
| 7 | infinity | 1.2 | 1.51509 | disc |

Materials are the index at the wavelength of the laser (0.6328 um), or a gradient glass of the table
below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.6328 | N00 | 1.63583 |
| 1 | 0.6328 | N01 | -6.852E-02 |
| 1 | 0.6328 | N02 | -1.326E-02 |
| 1 | 0.6328 | N03 | 5.3E-03 |
| 1 | 0.6328 | N04 | 5.524E-02 |
| 2 | 0.6328 | N00 | 1.59222 |
| 2 | 0.6328 | N01 | -4.15E-03 |
| 2 | 0.6328 | N02 | 1.6124E-01 |
| 2 | 0.6328 | N03 | -1.6042E-01 |
| 2 | 0.6328 | N04 | 5.524E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.089 | mm | 0.0164 | printed | table 5 |
| image | paraxial image distance | in the disc | 1.2 | mm | 0.02 | printed | table 1: thickness of the disc |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first lens is graded only near one of its surfaces. The patent gives the index piece by piece,
  so the lens is divided here by planes that do not bend the light. Surface numbers are therefore
  higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
