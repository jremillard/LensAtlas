# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 6

- lens: US6876501B2/example-6
- source: US6876501B2
- example: Example 6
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
| 1 | 2.001 | 1.683 | 1.52491/56.5 | diffractive, asphere |
| 2 | 24.912 | 0.575 | air | asphere |
| 3 | 0.982 | 1.088 | 1.52491/56.5 | asphere |
| 4 | -5.337 | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.10247 | -5.5546E-03 | -1.5637E-03 | -4.5979E-04 | -9.073E-05 | -4.8123E-06 | 9.7834E-06 | -3.0273E-06 |
| 2 | -354.211152 | 2.87649E-03 | 7.13128E-04 | 2.32361E-03 | -2.71692E-03 | 1.22473E-03 | 0 | 0 |
| 3 | -0.312587 | 2.15505E-02 | -3.40499E-02 | 1.20851E-01 | -1.07335E-01 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -1.5428E-02 | -1.6716E-04 | -4.3482E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 6 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 6: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
