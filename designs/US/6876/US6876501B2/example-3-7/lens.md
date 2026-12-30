# Blue-laser disc optics with beam expander, NA 0.85, example 3-7

- lens: US6876501B2/example-3-7
- source: US6876501B2
- example: Example 3-7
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
one face correct the color error when the laser changes its wavelength. The same optics also read a
DVD with red light. From Konica.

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
| 1 | -19.32 | 0.8 | 1.66845/24.3 | asphere |
| 2 | 14.882 | 2 | air | asphere |
| 3 | infinity | 1 | 1.52491/56.5 |  |
| 4 | -8.046 | 4 | air |  |
| 5 | 2.191 | 1.514 | 1.52491/56.5 | diffractive, asphere |
| 6 | 14.494 | 0.332 | air | asphere |
| 7 | 1.041 | 1.1 | 1.52491/56.5 | asphere |
| 8 | infinity | 0.4 | air |  |
| 9 | infinity | 0.1 | 1.6195/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 44.971394 | 2.12008E-03 | -7.38326E-05 | -4.51694E-04 | 0 |
| 2 | 36.803919 | -2.22701E-04 | -2.17421E-04 | -4.11907E-04 | 0 |
| 5 | -0.23074 | -8.8938E-03 | -1.6455E-03 | -2.0864E-03 | -3.471E-04 |
| 6 | 1.833506 | 1.0457E-02 | -6.10124E-03 | -4.73274E-03 | 2.08277E-03 |
| 7 | -0.28033 | 1.96148E-02 | -2.75545E-02 | 4.04679E-02 | -6.40745E-03 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -8E-03 | -3.4516E-03 | -1.2546E-03 | 2.0867E-04 | -1.868E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.435 | mm | 0.00574 | printed | table 66: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 5 to 8 | 1.765 | mm | 0.0141 | printed | table 66 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 66: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The patent uses the lens also with red light of 0.655 um for discs with a layer of 0.6 mm (DVD,
  numerical aperture 0.65). The indexes are then 1.50641 for 1.52491, 1.57654 for 1.6195, 1.61439
  for 1.66845, and the spaces are others: see the table in the text. Only the blue light is written
  here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
