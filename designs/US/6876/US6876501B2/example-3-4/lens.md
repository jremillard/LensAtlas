# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 3-4

- lens: US6876501B2/example-3-4
- source: US6876501B2
- example: Example 3-4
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
| 1 | 1.883 | 1.309 | 1.52491/56.5 | diffractive, asphere |
| 2 | -55.13 | 0.359 | air | asphere |
| 3 | 1.296 | 1.049 | 1.52491/56.5 | asphere |
| 4 | -21.566 | 0.387 | air |  |
| 5 | infinity | 0.1 | 1.6195/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.37981 | -1.0931E-02 | -3.1721E-03 | -1.7479E-03 | -7.8801E-04 |
| 2 | -49089.66873 | -4.92871E-03 | -9.05121E-03 | -1.32381E-03 | 6.54215E-04 |
| 3 | -0.113585 | 2.91925E-02 | -7.87386E-02 | 4.84959E-02 | 9.07817E-04 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -8E-03 | -1.2409E-03 | -3.7079E-04 | -5.2757E-04 | 1.7619E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 62 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 62: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table exchanges the names d4 and d5: it prints 0.1 and 0.6 mm for the space in front of the
  disc. These are the two disc thicknesses, so the values are exchanged here.
- The patent uses the lens also with red light of 0.655 um for discs with a layer of 0.6 mm (DVD,
  numerical aperture 0.65). The indexes are then 1.50641 for 1.52491, 1.57654 for 1.6195, and the
  spaces are others: see the table in the text. Only the blue light is written here.
- The table was read by an AI from the text of the patent and traced before it was taken.
