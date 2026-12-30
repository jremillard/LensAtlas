# Collimator and objective with diffractive rings for DVD and CD, DVD, NA 0.6

- lens: US6791932B1/example-1-dvd
- source: US6791932B1
- example: Example 1 with the DVD in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.7141
- magnification: -0.333
- numerical_aperture: 0.495
- wavelength_um: 0.65
- reading: AI

## Description

Optics by Asahi (Pentax) that read DVD and CD. The light of the laser goes through a collimator lens
and then the objective. Rings on the front face of the objective correct the spherical aberration
that comes from the different thickness of the cover layers. Here with the DVD: cover layer 0.6 mm,
light of 650 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at 650 nm, first
  order. A negative C2 focuses.

## System

- Object at a distance of 4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1648.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51405 | plate |
| 2 | infinity | 2.928 | air |  |
| 3 | 53.056 | 2 | 1.58642 | collimator |
| 4 | -8 | 10 | air | asphere |
| 5 | 2.511 | 2.4 | 1.54082 | objective, diffractive, asphere |
| 6 | -10.401 | 2.279 | air | asphere |
| 7 | infinity | 0.6 | 1.5803 | cover layer of the disc |
| 8 | infinity | 0.0001279 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.736 | 0 | 5.2E-07 | 0 | 0 | 0 |
| 5 | -0.47 | 2.27E-04 | 4.9E-05 | 4.1E-06 | 9.27E-06 | -1.244E-06 |
| 6 | 0 | 8.607E-03 | -7.203E-04 | -4.525E-05 | 7.031E-06 | 0 |

Diffractive terms, in mm of light path at 0.65 µm:

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 5 | 0.000201721 | -1.53426E-05 | 1.57677E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.333 | 1 | 0.00133 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table here has the inner one, up to 1.98 mm from the axis. The outer
  one has the radius 2.511, K -0.47, A4 -0.00014, A6 4.4e-05, A8 -4.6e-06, A10 1.9e-06, A12 -6e-07,
  P0 9 (P are the terms of the path of the rings in waves).
- The table has only the inner zone, so the aperture here is 0.495 at the disc; the whole lens with
  the outer zone has 0.6.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.495, times the
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
