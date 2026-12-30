# Blue-laser disc objective, NA 0.85, f = 1.76 mm, example 27

- lens: US6876501B2/example-27
- source: US6876501B2
- example: Example 27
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
- Stop: surface 1, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.464 | 1.93 | 1.52491/56.5 | asphere |
| 2 | -6.976 | 0.1 | air | asphere |
| 3 | 1.532 | 1.1 | 1.52491/56.5 | asphere |
| 4 | 7.612 | 0.103 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.315621 | -7.42369E-03 | -1.28636E-03 | -1.5341E-03 | -1.08655E-04 | -5.15232E-06 | 1.8915E-05 | -3.48696E-05 |
| 2 | -196.646 | 9.81444E-03 | -2.35743E-03 | 2.70656E-04 | -3.91136E-03 | 1.65621E-03 | 0 | 0 |
| 3 | -2.18891 | 8.91751E-02 | -7.91219E-02 | 1.08852E-01 | -5.75598E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | table 41 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 43: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
