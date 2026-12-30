# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 5

- lens: US6876501B2/example-5
- source: US6876501B2
- example: Example 5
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
| 1 | 2.344 | 3.201 | 1.52491/56.5 | asphere |
| 2 | -5.218 | 0.1 | air | asphere |
| 3 | 0.911 | 1.028 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.091659 | -6.63594E-03 | -1.17822E-03 | -2.65531E-04 | 1.08093E-05 | 1.70171E-05 | -4.96141E-05 | 1.13761E-05 |
| 2 | -28.340577 | 2.63271E-02 | -4.7216E-02 | 1.09902E-02 | 5.18183E-03 | 0 | 0 | 0 |
| 3 | 0.052454 | 3.04019E-02 | -1.05823E-02 | -2.49552E-02 | -2.4459E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 5 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 5: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
