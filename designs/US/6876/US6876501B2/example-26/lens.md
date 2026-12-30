# Blue-laser disc objective, NA 0.85, f = 1.76 mm, example 26

- lens: US6876501B2/example-26
- source: US6876501B2
- example: Example 26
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
| 2 | 1.776 | 2 | 1.52491/56.5 | asphere |
| 3 | 7.12 | 0.1 | air | asphere |
| 4 | 0.975 | 1.1 | 1.52491/56.5 | asphere |
| 5 | infinity | 0.253 | air |  |
| 6 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18058 | -5.9021E-03 | 1.2566E-03 | -1.6003E-03 | -4.1637E-04 | 3.3619E-05 | 1.7795E-04 | -6.6205E-05 |
| 3 | 33.791 | 2.1872E-02 | -2.413E-02 | -1.2718E-02 | 2.2673E-02 | -1.3767E-02 | 0 | 0 |
| 4 | -0.77858 | 1.2025E-01 | -5.8633E-02 | 1.9722E-01 | -1.1463E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | table 41 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 40: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
