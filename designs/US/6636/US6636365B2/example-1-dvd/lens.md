# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.473

- lens: US6636365B2/example-1-dvd
- source: US6636365B2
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
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 655
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.177.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.11407 | 2.2 | 1.54094 | objective, diffractive, asphere |
| 2 | -8.22482 | 1.7529 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | -0.0006988 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.2075 | 2.0119E-02 | -7.065E-04 | -4.3563E-04 | 8.8717E-05 | 0 | 0 |
| 2 | 2.8703 | 2.2701E-02 | -1.2631E-02 | 5.8438E-03 | -1.6771E-03 | 2.4271E-04 | -1.2458E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.001836547 | 0.0006721028 | -0.0003351508 | 5.193331E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.5885 mm from the
  axis. The outer one, only for the DVD: radius 2.48705, K 0.062742, A4 0.014278, A6 -0.0062694, A8
  0.0011432, A10 -0.00014237; light path of the rings in mm at 655 nm: C2 0.023672, C4 -0.022032, C6
  0.0082055, C8 -0.0015045, C10 0.00010754.
- Misprint corrected: the four path terms of the inner zone are B4 to B10; the patent text calls
  them B2 to B8. With the printed names the wave error is 1 wave, with B4 to B10 it is 0.003 waves
  or less with both discs.
- The rings are made for 720 nm; the table has their light path at 655 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
