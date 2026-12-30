# Collimator lens with a gradient along the axis, f = 12 mm, NA 0.3, example 1

- lens: US4758071A/example-1
- source: US4758071A
- example: Example 1
- type: collimator
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens that makes the light of a laser diode parallel, for example in an optical disc player.
The index is highest at the curved face and falls along the axis. That corrects the spherical
aberration as an asphere would. The gradient is made by dipping the glass into molten salt. From
Nippon Sheet Glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 7.2.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.9 | 0.8 | gradient 1 |  |
| 2 | infinity | 1.4 | 1.6 | plane where the gradient ends |
| 3 | infinity | 0.8 | gradient 2 | plane where the gradient begins |
| 4 | -249.8 | 10.18852 | air |  |

Materials are the index, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.641 |
| 1 | 0.5876 | N01 | -5.14E-02 |
| 2 | 0.5876 | N00 | 1.6 |
| 2 | 0.5876 | N01 | 5.14E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index piece by piece, so the lens is divided here by planes that do not bend
  the light. Surface numbers are therefore higher than in the patent.
- The patent does not print the wavelength of the index. The d line is assumed here.
- The table runs from the side of the parallel light, against the light of the laser.
- The thickness is not printed. It is the sum of the three layers, 0.8 + 1.4 + 0.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
