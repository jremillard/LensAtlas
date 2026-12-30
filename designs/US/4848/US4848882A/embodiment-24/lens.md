# Ball lens with a spherical index gradient, f = 1, NA 0.75, embodiment 24

- lens: US4848882A/embodiment-24
- source: US4848882A
- example: Embodiment 24
- type: single lens
- elements: 1
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.75
- wavelength_um: 0.5876
- reading: AI

## Description

A full glass ball whose index changes with the distance from its center. That removes the spherical
aberration at a very large aperture, and the gradient for blue light also corrects the color error.
Because every direction is alike, the ball works over a wide field. The picture lies on the rear
face of the ball. The patent thinks of the eye of a robot, of reflectors that send light back and of
lamps. From Canon.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.5.
- Field: not given in the text.
- Wavelengths: 0.5876 and 0.4358 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1 | 2 | gradient 1 |  |
| 2 | -1 | 0 | air |  |

The material is the gradient glass of the table below.

| gradient | wavelength (um) | center | D0 | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1 | 1.70514 | 0 | -2.91741E-01 | 0 | -3.09493E-02 | 0 | 2.94544E-01 |
| 1 | 0.4358 | 1 | 1.72334 | 0 | -2.88937E-01 | 0 | -3.58183E-02 | 0 | 3.46505E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 |  | 0.004 | printed | table 2 |
| image | paraxial image distance |  | 0 |  | 0.004 | printed | text: the picture lies on the rear face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are divided by the focal length, as in the patent.
- The lens is a full ball. The picture lies on its rear face, a sphere around the center of the
  ball, so a flat sensor would not be sharp away from the axis.
- Stop: the text names a stop S in FIG. 4A, which cuts off stray light, but does not say where it
  stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
