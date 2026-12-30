# Blue-laser disc objective, NA 0.85, f = 2.2 mm, example 2-3

- lens: US6876501B2/example-2-3
- source: US6876501B2
- example: Example 2-3
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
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
| 1 | 2.573 | 3 | 1.52491/56.5 | asphere |
| 2 | 3.988 | 0.1 | air | diffractive |
| 3 | 1.063 | 1.4 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.3 | air |  |
| 5 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.14467 | -2.0768E-03 | 3.6286E-04 | -4.4009E-04 | 6.45E-05 | 1.9781E-06 | -1.4141E-06 | -1.1355E-07 |
| 3 | -0.77377 | 6.9293E-02 | 3.5988E-04 | 5.0716E-02 | -1.7712E-02 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -3.4997E-02 | 2.6307E-03 | -1.2966E-03 | 5.6267E-05 | -1.7531E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.0088 | printed | table 46 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 49: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
