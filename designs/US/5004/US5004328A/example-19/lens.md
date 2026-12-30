# Ball lens with a spherical index gradient and the image on its back, f = 1

- lens: US5004328A/example-19
- source: US5004328A
- example: Numerical Example 19 in text.md
- type: ball lens
- elements: 1
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A full glass ball by Canon Kabushiki Kaisha whose index changes with the distance from its center,
from the patent "Spherical lens and imaging device using the same". The gradient removes the
spherical aberration and most of the color error. The image lies on the back of the ball.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm) and the g line (435.8 nm).
- Spherical gradient: the index is the same on spheres around a point of the axis, whose z is the
  column center, measured from the vertex of the surface where the glass begins. n(d) = D0 + D1 d +
  D2 d² + …, where d is the distance from this center.

## System

- Object at infinity.
- Stop: 2 behind surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 3, sphere with the radius -1.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1 | 2 | gradient 1 | element 1 |
| 2 | -1 | 0 | air |  |
| 3 | -1 |  |  | image |

The material is the gradient glass of the table below.

| gradient | wavelength (um) | center | D0 | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1 | 1.70 | 0 | -2.92501E-01 | 0 | -3.08353E-02 | 0 | 2.82057E-01 |
| 1 | 0.4358 | 1 | 1.71592 | 0 | -2.91426E-01 | 0 | -3.76254E-02 | 0 | 2.96988E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Numerical example 19 in text.md |
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.003 | printed | Numerical example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a ball with the radius 1.
- Stop: the text puts the diaphragm on a plane through the centre of the ball.
- The lens has no axis of its own: every direction is treated alike. The image lies on a sphere
  around the same centre with the focal length as its radius.
- The gradient is printed for the d line and the g line.
- The table was read by an AI from the text of the patent and traced before it was taken.
