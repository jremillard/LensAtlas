# Objective with diffractive rings for DVD and CD, CD, 3.38 mm, NA 0.47

- lens: US6660985B2/example-1-cd
- source: US6660985B2
- example: Example 1 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- numerical_aperture: 0.47
- wavelength_um: 0.785
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. Rings on the front face correct the spherical
aberration that comes from the different thickness of the cover layers. Here with the CD: cover
layer 1.2 mm, light of 785 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 785 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.177.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0456 | 2.2 | 1.52541 | objective, diffractive, asphere |
| 2 | -8.5402 | 1.367 | air | asphere |
| 3 | infinity | 1.2 | 1.57063 | cover layer of the disc |
| 4 | infinity | -0.0017568 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.98338 | 6.3487E-03 | -1.6489E-03 | 6.3727E-04 | -8.1296E-05 |
| 2 | 14.634 | 1.0692E-02 | 2.8299E-03 | -1.6221E-03 | 2.3415E-04 |

Diffractive terms, in mm of light path at 0.785 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -2.849472E-05 | 4.018101E-05 | -0.001077962 | 0.0002795385 | -2.822232E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.5885 mm from the
  axis. The outer one, only for the DVD: radius 2.0445, K -1.0028, A0 0.001789, A4 0.0060578, A6
  -0.0022128, A8 0.00077587, A10 -5.9207e-05; light path of the rings in waves at 655 nm: C0 2.8259,
  C2 -1.197, C4 -0.6124, C6 -1.25, C8 0.27435, C10 0.00045353.
- The terms of the rings are printed in waves.
- The rings are made for 1000 nm; the table has their light path at 785 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
