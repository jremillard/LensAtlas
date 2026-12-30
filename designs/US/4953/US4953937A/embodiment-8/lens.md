# Illumination lens of an endoscope, 1.111 mm, one aspheric lens

- lens: US4953937A/embodiment-8
- source: US4953937A
- example: Embodiment 8, in text.md
- type: endoscope illumination lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.111
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny lens that stands between two bundles of glass fibers in an endoscope, by Olympus. It takes
the light of the first bundle and throws it into the second. The aspheric surfaces bend the outer
rays less than an ordinary lens would. So the second bundle gets more light at large angles, and the
edge of the view becomes brighter. From the patent "Illumination optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes aspheres with P = 1 + K. E, F and G are the terms of the 4th, 6th and 8th power.
  The term B (2nd power) is zero.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1013 | 1.9998 | 1.78472 / 25.70 | asphere |
| 2 | -0.8432 | 0.2239526 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.6443 | -3.3017E-02 | 2.1916E-03 | -1.0968E-07 |
| 2 | -18.7885 | -3.1311E-02 | -2.1931E-03 | 1.0967E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.111 | mm | 0.0044 | printed | head of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam has the radius D = 1 of the light guide, printed with the lens. A ray at this height
  leaves at 45 degrees to the axis (calculated).
- The patent also prints how fast the angle grows with the height of the ray (value I). The sine of
  the calculated angles gives the same curve in most examples, which proves P = 1 + K.
- The lens is not made for sharp pictures. Only the paraxial focal length is compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
