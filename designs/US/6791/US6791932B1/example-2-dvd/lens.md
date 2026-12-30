# Collimator and objective with diffractive rings for DVD and CD, DVD, NA 0.6

- lens: US6791932B1/example-2-dvd
- source: US6791932B1
- example: Example 2 with the DVD in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.4455
- magnification: -0.33
- numerical_aperture: 0.506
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at 650
  nm, first order. A negative C2 focuses.

## System

- Object at a distance of 9.101 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.167.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.677 | 1.5 | 1.58642 | collimator |
| 2 | -6.17 | 10 | air | asphere |
| 3 | 2.152 | 2.3 | 1.54082 | objective, diffractive, asphere |
| 4 | -7.294 | 1.653 | air | asphere |
| 5 | infinity | 0.6 | 1.5803 | cover layer of the disc |
| 6 | infinity | -0.00046 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.4 | 1.406E-04 | 2.6E-06 | 3.7E-08 | 0 | 0 |
| 3 | -0.56 | 2.149E-03 | -2.345E-04 | 3.55E-04 | -3.31E-05 | 8.3E-07 |
| 4 | 0 | 1.76E-02 | -1.9E-05 | -1.94E-03 | 6.78E-04 | -7.97E-05 |

Diffractive terms, in mm of light path at 0.65 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -0.003030918 | 0.0005866705 | -0.0001356745 | 7.9287E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.33 | 1 | 0.00132 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table here has the inner one, up to 1.67 mm from the axis. The outer
  one has the radius 2.144, K -0.56, A4 0.0016, A6 -0.00054, A8 0.00022, A10 -2.39e-05, A12
  1.52e-06, P2 -3.94187, P4 0.45269, P6 -0.50432, P8 0.08305 (P are the terms of the path of the
  rings in waves).
- The table has only the inner zone, so the aperture here is 0.506 at the disc; the whole lens with
  the outer zone has 0.6.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.506, times the
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
