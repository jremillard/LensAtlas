# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 4

- lens: US6876501B2/example-4
- source: US6876501B2
- example: Example 4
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
| 1 | 1.692 | 2.663 | 1.52491/56.5 | asphere |
| 2 | 3.683 | 0.1 | air | asphere |
| 3 | 0.707 | 0.844 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.207684 | -3.43685E-03 | -1.70996E-03 | -4.37574E-04 | 5.11484E-05 | 8.78473E-08 | -3.00568E-06 | -1.17105E-05 |
| 2 | 14.660631 | -5.39072E-02 | 9.54683E-02 | -5.08916E-02 | -1.13718E-01 | 0 | 0 | 0 |
| 3 | -0.34064 | -2.97686E-02 | 1.379836E-01 | 6.22567E-01 | -1.31808E+00 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 4 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 4: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
