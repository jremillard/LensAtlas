# Blue-laser disc optics with beam expander, NA 0.85, example 19

- lens: US6876501B2/example-19
- source: US6876501B2
- example: Example 19
- type: optical disc lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Beam expander and objective for a blue-laser disc player. The light arrives parallel. The objective
has two lenses and a numerical aperture of 0.85. Part of the lenses in front of it move along the
axis. This changes how strongly the light spreads and corrects the spherical aberration that comes
from a disc of another thickness, from heat or from another wavelength. Fine ring-shaped grooves on
three faces correct the color error when the laser changes its wavelength. From Konica.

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
- Stop: surface 5, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.202 | 0.8 | 1.52491/56.5 | asphere |
| 2 | 15.224 | 1.5 | air | asphere |
| 3 | 13.592 | 1.2 | 1.52491/56.5 | diffractive |
| 4 | -419.053 | 3 | air | diffractive |
| 5 | 1.944 | 1.7 | 1.52491/56.5 | diffractive, asphere |
| 6 | 32.238 | 0.6 | air | asphere |
| 7 | 0.959 | 1.1 | 1.52491/56.5 | asphere |
| 8 | -6.676 | 0.15 | air |  |
| 9 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -45.250451 | 9.21085E-04 | 6.5964E-04 | -1.18168E-04 | -6.5408E-06 | 0 | 0 | 0 |
| 2 | 42.724519 | 7.33944E-04 | 4.36368E-04 | -1.2025E-04 | -1.05031E-05 | 0 | 0 | 0 |
| 5 | -0.10167 | -6.3824E-03 | -1.0712E-03 | -3.8459E-04 | -8.7158E-05 | 2.9718E-06 | 8.3886E-06 | -4.1865E-06 |
| 6 | -347.282906 | 3.11088E-03 | 8.42228E-04 | 2.79401E-03 | -2.61774E-03 | 1.01541E-03 | 8.3886E-06 | -4.1865E-06 |
| 7 | -0.290745 | 2.06726E-02 | -2.2747E-02 | 1.12447E-01 | -9.70951E-02 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -3.7752E-03 | -3.0596E-04 |
| 4 | -3.8256E-03 | 6.0638E-05 |
| 5 | -6.3411E-03 | -9.0875E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.586 | mm | 0.00634 | printed | table 19: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 5 to 8 | 1.765 | mm | 0.0141 | printed | table 19 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 19: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A6 of surface 7 as -0.227468. The same objective is printed in other examples of
  this patent with -0.022747, and only with that value does the light come together. The value is
  corrected here.
- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
