# Blue-laser disc objective, NA 0.85, f = 2.2 mm, example 24

- lens: US6876501B2/example-24
- source: US6876501B2
- example: Example 24
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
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
| 2 | 2.454 | 2.85 | 1.52491/56.5 | asphere |
| 3 | 8.957 | 0.1 | air | asphere |
| 4 | 1.108 | 1.4 | 1.52491/56.5 | asphere |
| 5 | infinity | 0.3 | air |  |
| 6 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14194 | -2.2034E-03 | 1.518E-04 | -2.5653E-04 | -3.5698E-05 | 2.1881E-06 | 8.7335E-06 | -1.9481E-06 |
| 3 | 37.095 | 7.5947E-03 | -9.4569E-03 | -2.6912E-03 | 4.7391E-03 | -1.9974E-03 | 0 | 0 |
| 4 | -0.71132 | 6.5324E-02 | -1.5684E-02 | 5.469E-02 | -1.967E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.0088 | printed | table 41 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 38: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
