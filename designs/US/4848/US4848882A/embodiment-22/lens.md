# Ball lens with a spherical index gradient, f = 1, NA 0.95, embodiment 22

- lens: US4848882A/embodiment-22
- source: US4848882A
- example: Embodiment 22
- type: single lens
- elements: 1
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: AI

## Description

A full glass ball whose index changes with the distance from its center. That removes the spherical
aberration at a very large aperture. Because every direction is alike, the ball works over a wide
field. The picture lies on the rear face of the ball. The patent thinks of the eye of a robot, of
reflectors that send light back and of lamps. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Spherical gradient: the index is the same on spheres around a point of the axis, whose z is the
  column center, measured from the vertex of the surface where the glass begins. n(d) = D0 + D1 d +
  D2 d² + …, where d is the distance from this center.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.9.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1 | 2 | gradient 1 |  |
| 2 | -1 | 0 | air |  |

The material is the gradient glass of the table below.

| gradient | wavelength (um) | center | D0 | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1 | 1.65 | 0 | -3E-01 | -5.44147E-03 | -1.28806E-01 | -2.43716E-01 | 6.42899E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 |  | 0.004 | printed | table 1 |
| image | paraxial image distance |  | 0 |  | 0.004 | printed | text: the picture lies on the rear face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are divided by the focal length, as in the patent.
- The lens is a full ball. The picture lies on its rear face, a sphere around the center of the
  ball, so a flat sensor would not be sharp away from the axis.
- The patent does not print the wavelength of the index. The d line is assumed here.
- The table prints N5 as +2.43716e-1. With it the focal length comes out as 1.099 instead of 1. With
  the minus sign it is 0.998 and the light comes together as well as in the other embodiments with
  this aperture. So the plus sign is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
