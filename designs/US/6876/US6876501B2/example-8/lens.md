# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 8

- lens: US6876501B2/example-8
- source: US6876501B2
- example: Example 8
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
cover layer of the disc. Fine ring-shaped grooves on two faces correct the color error when the
laser changes its wavelength. From Konica.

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
| 1 | 1.959 | 1.673 | 1.52491/56.5 | diffractive, asphere |
| 2 | 20.12 | 0.586 | air | diffractive, asphere |
| 3 | 1 | 1.085 | 1.52491/56.5 | asphere |
| 4 | -6.478 | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.12837 | -6.8769E-03 | -1.2838E-03 | -3.9729E-04 | -8.5426E-05 | -4.2277E-06 | 3.0743E-06 | -4.1621E-06 |
| 2 | -347.28 | 3.5358E-03 | 5.3892E-04 | 2.287E-03 | -2.5233E-03 | 7.7429E-04 | 0 | 0 |
| 3 | -0.309757 | 1.41331E-02 | -2.45971E-02 | 1.10065E-01 | -1.02902E-01 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -1.0117E-02 | -1.2794E-04 |
| 2 | -1.1317E-02 | -1.5484E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 8 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 8: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
