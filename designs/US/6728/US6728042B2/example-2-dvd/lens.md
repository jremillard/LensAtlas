# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.473

- lens: US6728042B2/example-2-dvd
- source: US6728042B2
- example: Example 2 with the DVD in text.md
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
- Entrance pupil diameter 3.178.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.14712 | 2.2 | 1.5409 | objective, diffractive, asphere |
| 2 | -7.58221 | 1.77 | air | asphere |
| 3 | infinity | 0.6 | 1.5775 | cover layer of the disc |
| 4 | infinity | 0.001296 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.155102 | 2.07599E-02 | -1.71907E-03 | 1.98251E-04 | -3.21847E-05 | 0 | 0 |
| 2 | 13.843738 | 2.7013E-02 | -9.54051E-03 | 4.6359E-03 | -1.79121E-03 | 3.95718E-04 | -3.00636E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.0007458682 | 1.129076E-05 | -6.802634E-05 | 7.680202E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.589 mm from the
  axis. The outer one, only for the DVD: radius 2.04118, K -0.94976, A4 -0.00698492, A6 0.00247667,
  A8 0.000844143, A10 -0.00030713, A12 9.72309e-06, A14 2.83698e-06; light path of the rings in
  waves at 655 nm: C2 15.0087, C4 -21.2674, C6 9.39532, C8 -1.95177, C10 0.153761.
- The terms of the rings are printed in waves.
- Misprint corrected: b8 of the inner zone is -0.103857; the patent text has it without the minus
  sign. As printed the wave error is 1 wave, with the minus sign below 0.02 waves.
- Misprint corrected: the distance to the CD is 1.41 mm, the patent text has 1.31. The paraxial
  focus lies 1.4075 mm behind the lens plus the cover layer.
- The rings are made for 655 nm; the table has their light path at 655 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.011 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
