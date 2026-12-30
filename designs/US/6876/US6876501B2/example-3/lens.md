# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 3

- lens: US6876501B2/example-3
- source: US6876501B2
- example: Example 3
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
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
| 1 | 1.609 | 1.737 | 1.52491/56.5 | asphere |
| 2 | 20.403 | 0.309 | air | asphere |
| 3 | 0.95 | 1.04 | 1.52491/56.5 | asphere |
| 4 | 1.67 | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.176315 | -9.82791E-03 | -2.39662E-03 | -7.38613E-04 | -3.26873E-04 | -5.5118E-05 | 5.01483E-05 | -3.1723E-05 |
| 2 | 238.838905 | 2.27228E-03 | -9.01448E-04 | -8.65489E-04 | -1.31119E-03 | 0 | 0 | 0 |
| 3 | 0.06676 | -7.46263E-03 | -6.74263E-03 | -7.25839E-03 | 4.83039E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 3 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 3: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
