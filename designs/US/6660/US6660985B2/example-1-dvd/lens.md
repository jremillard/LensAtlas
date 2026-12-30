# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.473

- lens: US6660985B2/example-1-dvd
- source: US6660985B2
- example: Example 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- numerical_aperture: 0.473
- wavelength_um: 0.655
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. Rings on the front face correct the spherical
aberration that comes from the different thickness of the cover layers. Here with the DVD: cover
layer 0.6 mm, light of 655 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 655 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 655 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.177.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0456 | 2.2 | 1.52915 | objective, diffractive, asphere |
| 2 | -8.5402 | 1.728 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | 0.0009497 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.98338 | 6.3487E-03 | -1.6489E-03 | 6.3727E-04 | -8.1296E-05 |
| 2 | 14.634 | 1.0692E-02 | 2.8299E-03 | -1.6221E-03 | 2.3415E-04 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -2.377585E-05 | 3.352683E-05 | -0.000899446 | 0.0002332455 | -2.354856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.5885 mm from the
  axis. The outer one, only for the DVD: radius 2.0445, K -1.0028, A0 0.001789, A4 0.0060578, A6
  -0.0022128, A8 0.00077587, A10 -5.9207e-05; light path of the rings in waves at 655 nm: C0 2.8259,
  C2 -1.197, C4 -0.6124, C6 -1.25, C8 0.27435, C10 0.00045353.
- The terms of the rings are printed in waves.
- The rings are made for 1000 nm; the table has their light path at 655 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.002 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
