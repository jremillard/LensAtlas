# Blue-laser disc optics with beam expander, NA 0.85, example 18

- lens: US6876501B2/example-18
- source: US6876501B2
- example: Example 18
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
one face correct the color error when the laser changes its wavelength. From Konica.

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
| 1 | -23.128 | 0.8 | 1.66845/24.3 | asphere |
| 2 | 18.832 | 1.5 | air | asphere |
| 3 | 25.516 | 1.2 | 1.52491/56.5 |  |
| 4 | -14.288 | 3 | air |  |
| 5 | 1.944 | 1.7 | 1.52491/56.5 | diffractive, asphere |
| 6 | 32.238 | 0.6 | air | asphere |
| 7 | 0.959 | 1.1 | 1.52491/56.5 | asphere |
| 8 | -6.676 | 0.15 | air |  |
| 9 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.80338 | 7.92641E-06 | 2.07367E-05 | -3.04918E-05 | -2.02154E-05 | 0 | 0 | 0 |
| 2 | -3.8109 | -6.07994E-05 | -1.68746E-05 | -4.30104E-06 | -2.22084E-05 | 0 | 0 | 0 |
| 5 | -0.10169 | -6.3824E-03 | -1.0712E-03 | -3.8459E-04 | -8.7158E-05 | 2.9718E-06 | 8.3886E-06 | -4.1865E-06 |
| 6 | -347.282906 | 3.11088E-03 | 8.42221E-04 | 2.79401E-03 | -2.61774E-03 | 1.01541E-03 | 8.3886E-06 | -4.1865E-06 |
| 7 | -0.290745 | 2.06726E-02 | -2.2747E-02 | 1.12447E-01 | -9.70951E-02 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 5 | -6.3411E-03 | -9.0875E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.542 | mm | 0.00617 | printed | table 18: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 5 to 8 | 1.765 | mm | 0.0141 | printed | table 18 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 18: thickness of the cover layer |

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
