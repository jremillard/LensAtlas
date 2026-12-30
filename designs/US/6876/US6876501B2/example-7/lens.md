# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 7

- lens: US6876501B2/example-7
- source: US6876501B2
- example: Example 7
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
| 1 | 1.944 | 1.7 | 1.52491/56.5 | diffractive, asphere |
| 2 | 32.238 | 0.6 | air | asphere |
| 3 | 0.959 | 1.1 | 1.52491/56.5 | asphere |
| 4 | -6.676 | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.10167 | -6.3824E-03 | -1.0712E-03 | -3.8459E-04 | -8.7158E-05 | 2.9718E-06 | 8.3886E-06 | -4.1865E-06 |
| 2 | -347.282906 | 3.1109E-03 | 8.4228E-04 | 2.79401E-03 | -2.61774E-03 | 1.01541E-03 | 8.3886E-06 | -4.1865E-06 |
| 3 | -0.290745 | 2.06726E-02 | -2.27468E-02 | 1.12447E-01 | -9.70951E-02 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -6.3411E-03 | -9.0875E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 7 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 7: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Three values differ from the other examples with this objective (18, 19, 21): K of surface 1 is
  printed as -0.110336 instead of -0.10167, A6 as -0.0010172 instead of -0.0010712, and A4 of
  surface 2 as 0.00311808 instead of 0.0031109. The values of the other examples are used here; the
  path difference on the axis falls from 0.12 to 0.01 waves.
- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The table was read by an AI from the text of the patent and traced before it was taken.
