# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 2-8

- lens: US6876501B2/example-2-8
- source: US6876501B2
- example: Example 2-8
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
| 1 | 2.612 | 1.65 | 1.52491/56.5 | diffractive, asphere |
| 2 | 6.233 | 0.1 | air | asphere |
| 3 | 0.972 | 1.25 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.4 | air |  |
| 5 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49548 | 2.9615E-04 | -6.1487E-04 | -3.3916E-03 | 9.7337E-04 | -1.7352E-04 | 1.0522E-04 | -4.2179E-05 |
| 2 | 21.137 | 3.406E-02 | -2.7432E-02 | -2.7984E-02 | 4.3468E-02 | -1.5425E-02 | 0 | 0 |
| 3 | -0.97457 | 1.1859E-01 | 1.7351E-02 | 1.2713E-02 | 3.3984E-02 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -1.7999E-02 | -1.3878E-03 | -3.6276E-04 | 4.8713E-04 | -2.5245E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 46 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 56: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
