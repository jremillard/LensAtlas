# Objective with diffractive rings for DVD and CD, DVD, 2.5 mm, NA 0.5

- lens: US6710939B2/example-1-dvd
- source: US6710939B2
- example: Example 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- numerical_aperture: 0.5
- wavelength_um: 0.655
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. The front face has zones with diffractive rings; the
inner zone is sharp with both discs, the outer zones only with the DVD. Here with the DVD: cover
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
- Entrance pupil diameter 2.52.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54021 | 1.21 | 1.54094 | objective, diffractive, asphere |
| 2 | -8.03006 | 1.43039 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | -0.0001853 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.3012 | 2.1485E-02 | 3.284E-04 | -6.1242E-04 | -4.76E-05 | 0 | 0 |
| 2 | -81.183 | 2.6945E-03 | 1.0688E-02 | -1.6756E-02 | 1.0634E-02 | -3.2442E-03 | 3.8176E-04 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.003018895 | -0.001094112 | 0.0002341167 | -4.896846E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.6. It needs the outer zone too; the inner zone
  of the table gives 0.5.
- Surface 1 has 3 zones. The table here has the inner one, which works for DVD and CD, up to 1.26 mm
  from the axis. The others are only for the DVD. Zone 2 (up to 1.31 mm): radius 1.54214, thickness
  1.21683, K -0.64873, A4 0.033233, A6 -0.037087, A8 0.013902, A10 -0.0016324, A12 -0.00011219; path
  of the rings in waves at 655 nm: C2 6.1185, C4 -8.3947, C6 -1.9124, C8 1.1724, C10 -0.16541. Zone
  3 (from 1.31 mm): radius 1.52017, thickness 1.22262, K -0.70588, A4 0.031031, A6 -0.035492, A8
  0.014047, A10 -0.0018207, A12 -2.2631e-05; path of the rings in waves at 655 nm: C2 0.12299, C4
  -4.3191, C6 -1.8563, C8 0.30372, C10 0.14514.
- The text says that the terms of the rings are in radian, but only waves give a sharp focus. The
  rings are made for 730 nm. The table has them as light path at 655 nm, first order.
- Example 2 of the patent is the same lens but for the second zone, so it is not a file of its own.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
