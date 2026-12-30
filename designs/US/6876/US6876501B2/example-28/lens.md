# Blue-laser disc objective, NA 0.85, f = 1.76 mm, example 28

- lens: US6876501B2/example-28
- source: US6876501B2
- example: Example 28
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
| 1 | 2.658 | 2.75 | 1.52491/56.5 | asphere |
| 2 | 5.997 | 0.3 | air | asphere |
| 3 | 0.742 | 1.1 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.276 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.102398 | 6.92273E-04 | 1.80384E-03 | -1.95638E-03 | 1.17276E-04 | 1.46133E-04 | 9.36437E-06 | -1.65788E-05 |
| 2 | -4.87682 | 3.27502E-02 | -1.27613E-02 | 4.38628E-03 | -6.76883E-03 | 1.04086E-03 | 0 | 0 |
| 3 | -0.786356 | 1.95462E-01 | -8.49504E-02 | 5.2115E-01 | -2.22948E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | table 41 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 44: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
