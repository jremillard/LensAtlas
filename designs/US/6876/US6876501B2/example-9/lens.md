# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 9

- lens: US6876501B2/example-9
- source: US6876501B2
- example: Example 9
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
| 1 | 1.658 | 1.741 | 1.52491/56.5 | diffractive, asphere |
| 2 | 23.001 | 0.295 | air | asphere |
| 3 | 1.038 | 1.001 | 1.52491/56.5 | asphere |
| 4 | 2.848 | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.18259 | -1.1684E-02 | -2.4896E-03 | -5.2974E-04 | -2.9709E-04 | -7.7145E-05 | 4.4544E-05 | -2.1248E-05 |
| 2 | 292.538934 | 2.09616E-03 | -1.9396E-03 | -4.00256E-04 | -8.81532E-04 | 0 | 0 | 0 |
| 3 | 0.145033 | -1.85433E-02 | -2.14689E-02 | 5.24988E-03 | 5.34332E-02 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -1.4938E-02 | -2.4619E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 9 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 9: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
