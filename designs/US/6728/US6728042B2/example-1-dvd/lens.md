# Objective with diffractive rings for DVD and CD, DVD, 3.05 mm, NA 0.466

- lens: US6728042B2/example-1-dvd
- source: US6728042B2
- example: Example 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- numerical_aperture: 0.466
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
- Entrance pupil diameter 2.842.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.90222 | 1.72 | 1.5409 | objective, diffractive, asphere |
| 2 | -8.4895 | 1.7 | air | asphere |
| 3 | infinity | 0.6 | 1.5775 | cover layer of the disc |
| 4 | infinity | 0.0017382 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.389719 | 2.95732E-02 | -4.45906E-04 | -1.82777E-03 | 5.29511E-04 | -4.83804E-05 | 5.36708E-06 |
| 2 | 0.09742 | 2.60715E-02 | -1.68385E-02 | 7.51325E-03 | -1.8113E-03 | 1.79855E-04 | -2.22237E-06 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.00335157 | 0.001834838 | -0.001022226 | 0.0001901491 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.421 mm from the
  axis. The outer one, only for the DVD: radius 2.0419, K -0.405039, A0 0.003292, A4 0.0147184, A6
  -0.0080111, A8 0.00178291, A10 -0.00022839, A12 2.47574e-05, A14 -3.78447e-06; light path of the
  rings in waves at 655 nm: C2 -3.82807, C4 -3.35906, C6 1.72276, C8 -0.522086, C10 0.0572437.
- The terms of the rings are printed in waves.
- The rings are made for 655 nm; the table has their light path at 655 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.002 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
