# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 3-5

- lens: US6876501B2/example-3-5
- source: US6876501B2
- example: Example 3-5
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
changes its wavelength. The same optics also read a DVD with red light. From Konica.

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
| 1 | 2.479 | 1.36 | 1.52491/56.5 | diffractive, asphere |
| 2 | 36.391 | 0.494 | air | asphere |
| 3 | 1.02 | 1.083 | 1.52491/56.5 | asphere |
| 4 | infinity | 0.484 | air |  |
| 5 | infinity | 0.1 | 1.6195/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.14947 | -8.1974E-03 | -1.3168E-03 | -2.4204E-03 | -2.7064E-04 |
| 2 | -636.960794 | 3.44875E-03 | -8.19356E-03 | -4.30397E-03 | 1.38561E-03 |
| 3 | -0.356004 | 3.22674E-02 | -3.74793E-02 | 2.53643E-02 | -1.17646E-02 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | 0E+00 | -9.8787E-04 | -5.8176E-04 | -5.1035E-04 | 1.9833E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 63 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 63: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A10 of surface 3 as 0.0117646. The same objective is printed in other examples of
  this patent with -0.0117646, and only with that value does the light come together. The value is
  corrected here.
- The table exchanges the names d4 and d5: it prints 0.1 and 0.6 mm for the space in front of the
  disc. These are the two disc thicknesses, so the values are exchanged here.
- The patent uses the lens also with red light of 0.655 um for discs with a layer of 0.6 mm (DVD,
  numerical aperture 0.65). The indexes are then 1.50641 for 1.52491, 1.57654 for 1.6195, and the
  spaces are others: see the table in the text. Only the blue light is written here.
- The table was read by an AI from the text of the patent and traced before it was taken.
