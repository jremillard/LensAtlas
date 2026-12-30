# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 10

- lens: US6876501B2/example-10
- source: US6876501B2
- example: Example 10
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective for a blue-laser disc player, made of two lenses. It focuses parallel light through the
cover layer of the disc. Fine ring-shaped grooves on one face correct the color error when the laser
changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 1, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.692 | 2.526 | 1.52491/56.5 | diffractive, asphere |
| 2 | 3.304 | 0.1 | air | asphere |
| 3 | 0.727 | 0.79 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2256 | -6.1791E-03 | -1.0042E-03 | -6.474E-04 | -1.1578E-04 | 2.7678E-05 | 1.7069E-05 | -1.6811E-05 |
| 2 | 10.549426 | -1.31211E-01 | 9.84014E-02 | -4.97711E-02 | -7.31102E-02 | 0 | 0 | 0 |
| 3 | -0.37842 | -8.41437E-02 | -1.52828E-01 | 7.5172E-01 | -1.19708E+00 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -1.3812E-02 | -2.0039E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 10 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 10: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
