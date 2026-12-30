# Blue-laser disc objective, NA 0.8, f = 1.88 mm, example 29

- lens: US6876501B2/example-29
- source: US6876501B2
- example: Example 29
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- numerical_aperture: 0.8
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
- Aperture: numerical aperture 0.8.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.208 | 2.5 | 1.52491/56.5 | asphere |
| 2 | 15.38 | 0.1 | air | asphere |
| 3 | 0.976 | 1.3 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.189 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.233581 | -2.43201E-03 | 1.12674E-03 | -1.07623E-03 | -1.20538E-05 | 7.71852E-05 | 1.15301E-05 | -9.32159E-06 |
| 2 | 113.94 | 1.36912E-02 | -9.93318E-03 | -8.94324E-03 | 1.28839E-02 | -5.63917E-03 | 0 | 0 |
| 3 | -0.950388 | 1.30447E-01 | -1.13223E-02 | 1.36748E-01 | -5.56816E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | table 41 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 45: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
