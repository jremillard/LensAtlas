# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 1

- lens: US6876501B2/example-1
- source: US6876501B2
- example: Example 1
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
| 1 | 1.87 | 1.7 | 1.52491/56.5 | asphere |
| 2 | 21.104 | 0.6 | air | asphere |
| 3 | 0.916 | 1.1 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.110336 | -6.06085E-03 | -1.28275E-03 | -5.42297E-04 | -1.00527E-04 | -3.10215E-06 | 1.39738E-08 | -8.24879E-06 |
| 2 | 105.4694 | 7.29587E-03 | -1.8973E-03 | 4.80216E-04 | -2.10959E-03 | 6.07924E-04 | 0 | 0 |
| 3 | -0.193622 | 1.88729E-02 | -1.73007E-02 | 1.14561E-01 | -1.429E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 1 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 1: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A6 of surface 2 as -0.00128975. The same objective is printed in other examples
  of this patent with -0.0018973, and only with that value does the light come together. The value
  is corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
