# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 11

- lens: US6876501B2/example-11
- source: US6876501B2
- example: Example 11
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective for a blue-laser disc player, made of two lenses. It focuses parallel light through the
cover layer of the disc. Fine ring-shaped grooves on one face correct the color error when the laser
changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 1, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.469 | 3.149 | 1.52491/56.5 | diffractive, asphere |
| 2 | -5.129 | 0.1 | air | asphere |
| 3 | 0.917 | 0.994 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1751 | -8.1876E-03 | -1.0237E-03 | -5.1004E-04 | 4.5566E-07 | 7.3953E-05 | -5.7905E-05 | 8.9902E-06 |
| 2 | -6.663812 | 1.86959E-02 | -4.15246E-02 | 1.61642E-02 | -3.63829E-04 | 0 | 0 | 0 |
| 3 | 0.023136 | 9.98925E-03 | -3.44025E-02 | 3.33581E-02 | -2.805E-01 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -1.0363E-02 | -1.449E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 11 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 11: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The table was read by an AI from the text of the patent and traced before it was taken.
