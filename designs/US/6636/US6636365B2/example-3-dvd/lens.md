# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.513

- lens: US6636365B2/example-3-dvd
- source: US6636365B2
- example: Example 3 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- numerical_aperture: 0.513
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
- Entrance pupil diameter 3.448.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.081 | 2.2 | 1.52915 | objective, diffractive, asphere |
| 2 | -7.7425 | 1.7499 | air | asphere |
| 3 | infinity | 0.6 | 1.57685 | cover layer of the disc |
| 4 | infinity | 0.0004117 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.7919 | 3.0085E-02 | -4.3858E-03 | 7.0599E-04 | -6.0461E-05 | 0 | 0 |
| 2 | 12.215 | 2.6642E-02 | -1.1604E-02 | 5.7574E-03 | -1.6622E-03 | 2.2803E-04 | -9.5715E-06 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.00133611 | 6.541566E-05 | -3.984643E-05 | 2.586532E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.724 mm from the
  axis. The outer one, only for the DVD: radius 1.9401, K -0.61561, A4 -0.013167, A6 0.00095822, A8
  0.00053625, A10 -5.1391e-05, A12 -7.7984e-06; light path of the rings in mm at 655 nm: C2
  0.0075522, C4 -0.0086739, C6 0.0029392, C8 -0.00044636, C10 2.5503e-05.
- The rings are made for 730 nm; the table has their light path at 655 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.002 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
