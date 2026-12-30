# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 2-4

- lens: US6876501B2/example-2-4
- source: US6876501B2
- example: Example 2-4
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
| 1 | 2.24 | 2.3 | 1.52491/56.5 | diffractive, asphere |
| 2 | 5.44 | 0.1 | air | asphere |
| 3 | 0.849 | 1.1 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.218 | air |  |
| 5 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.034591 | -1.9458E-03 | 1.4238E-03 | -1.8833E-03 | 1.8744E-04 | 1.2949E-05 | 8.8928E-05 | -3.5496E-05 |
| 2 | 22.057 | 1.0346E-02 | -2.9696E-02 | -2.4668E-02 | 5.1817E-02 | -3.433E-02 | 0 | 0 |
| 3 | -0.75414 | 1.5243E-01 | -4.6739E-02 | 3.4088E-01 | -1.9156E-01 | 0 | 0 | 0 |

| surface | C2 |
|---|---|
| 1 | -1.8997E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 46 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 50: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
