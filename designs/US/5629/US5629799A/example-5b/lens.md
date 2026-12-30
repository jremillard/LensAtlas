# Objective lens for optical discs with a stepped color corrector, 3.29 mm, NA 0.55

- lens: US5629799A/example-5b
- source: US5629799A
- example: Example 5B in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, conic, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- wavelength_um: 0.633
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. Fine
ring-shaped steps on one surface work as a weak diffractive lens. They correct the change of focus
when the laser changes its color. The focal length is 3.29 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 633 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 633 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.619.
- Half field: 0.85 degrees.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51462 / 64.1 |  |
| 2 | 41 | 5 | air | steps, diffractive, asphere |
| 3 | 2.18 | 2.25 | 1.54151 / 55.6 | asphere |
| 4 | -6.25 | 1.341 | air | asphere |
| 5 | infinity | 1.2 | 1.58156 / 29.9 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 245 | 0 | 0 | 0 | 0 |
| 3 | -0.3265 | -2.263E-03 | -5.014E-04 | -7.162E-06 | -3.194E-05 |
| 4 | 0 | 1.67E-02 | -5.08E-03 | 8E-04 | -4.848E-05 |

Diffractive terms, in mm of light path at 0.633 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -0.006275854 | -0.0002296044 | -1.680032E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 4 |  | 3.29 | mm | 0.01316 | printed | Table 13B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stepped surface is entered as a smooth curve with a diffractive term. The steps are flat, one
  wavelength of path each. At the design wavelength they act like a plane; the curve and the term
  cancel.
- Reading and signs are proven by tracing: the light comes to the printed point, sharp to a few µm
  over the whole aperture.
- The distance between corrector and objective is free, the light is parallel there. 5 mm is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
