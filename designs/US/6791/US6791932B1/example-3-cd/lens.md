# Objective with diffractive rings for DVD and CD, CD, 3.223 mm, NA 0.45

- lens: US6791932B1/example-3-cd
- source: US6791932B1
- example: Example 3 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.223
- magnification: -0.1117
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

Optics by Asahi (Pentax) that read DVD and CD. Rings on the front face of the objective correct the
spherical aberration that comes from the different thickness of the cover layers. Here with the CD:
cover layer 1.2 mm, light of 780 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 780 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 780
  nm, first order. A negative C2 focuses.

## System

- Object at a distance of 31.385 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.05026.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.111 | 2.4 | 1.53677 | objective, diffractive, asphere |
| 2 | -5.782 | 1.544 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | cover layer of the disc |
| 4 | infinity | -0.0004375 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.56 | 2.56E-03 | -2.507E-03 | 1.1363E-03 | -1.0568E-04 | -6.2E-06 |
| 2 | 0 | 1.198E-02 | 1.174E-02 | -1.088E-02 | 3.381E-03 | -3.943E-04 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | 0.002305524 | -0.00194259 | 0.0007184424 | -6.35154E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.223 | mm | 0.0129 | printed | table in text.md |
| magnification | magnification |  | -0.1117 | 1 | 0.000447 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table here has the inner one, up to 1.63 mm from the axis. The outer
  one has the radius 2.111, K -0.56, A4 -0.001025, A6 0.0004166, A8 8.809e-05, A10 -3.198e-05, A12
  -5.1e-06, P0 -20 (P are the terms of the path of the rings in waves).
- Misprint corrected: the radius of surface 2 is -5.782, the patent text has -6.170, the radius of
  the collimator lens in example 2. As printed, the focal length is 3.238 mm and the wave error 0.23
  waves. With -5.782 the printed focal lengths (3.201 and 3.223 mm), the printed distances to both
  discs and a wave error of 0.002 waves come out together.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.45, times the
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
