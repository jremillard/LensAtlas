# Glass lens with a stepped plastic layer, objective lens for optical discs, 3.3 mm, NA 0.55

- lens: US5629799A/example-2d
- source: US5629799A
- example: Example 2D in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- wavelength_um: 0.78
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. Fine
ring-shaped steps on one surface work as a weak diffractive lens. They correct the change of focus
when the laser changes its color. The focal length is 3.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 780 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.63.
- Field: not given in the text.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.247307 | 0.04 | 1.51653 | steps, diffractive, asphere |
| 2 | 2.4 | 2.11 | 1.58252 / 61.2 |  |
| 3 | -9.585 | 1.355 | air | asphere |
| 4 | infinity | 1.2 | 1.57346 | disc |
| 5 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.361 | -1.618622E-03 | -1.633045E-04 | -2.114501E-05 | -5.491535E-07 | 3.902766E-07 |
| 3 | 0 | 1.32E-02 | -2.52E-03 | 5.58E-04 | -5.34E-05 | 0 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C2 | C4 |
|---|---|---|
| 1 | -0.0034398 | -0.000156 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 3 |  | 3.3 | mm | 0.0132 | printed | Table 3D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stepped surface is entered as a smooth curve with a diffractive term. Each step is one
  wavelength of path. The radius and the terms of the smooth curve were fitted to the printed
  formulas of the steps (the curve is their mean shape), exact to 0.001 µm. C2 and C4 are the
  printed numbers of steps times the wavelength.
- Reading and signs are proven by tracing: the light comes to the printed point, sharp to a few µm
  over the whole aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
