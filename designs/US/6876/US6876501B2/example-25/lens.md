# Blue-laser disc objective, NA 0.85, f = 1.76 mm, example 25

- lens: US6876501B2/example-25
- source: US6876501B2
- example: Example 25
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective for a blue-laser disc player, made of two lenses. It focuses parallel light through the
cover layer of the disc. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | aperture stop |
| 2 | 2.074 | 2.4 | 1.52491/56.5 | asphere |
| 3 | 8.053 | 0.1 | air | asphere |
| 4 | 0.863 | 1.1 | 1.52491/56.5 | asphere |
| 5 | infinity | 0.24 | air |  |
| 6 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.12955 | -3.7832E-03 | 5.1667E-04 | -1.178E-03 | -2.0628E-04 | 2.5941E-05 | 1.4917E-04 | -5.1578E-05 |
| 3 | 47.554 | 1.3641E-02 | -2.9201E-02 | -9.3339E-03 | 3.3011E-02 | -2.2626E-02 | 0 | 0 |
| 4 | -0.71425 | 1.3647E-01 | -5.3414E-02 | 3.0269E-01 | -1.6898E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | table 41 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 39: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last term of surface 3 is printed as A1. It is A12, as in example 5-3.
- The table was read by an AI from the text of the patent and traced before it was taken.
