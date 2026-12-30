# Blue-laser disc optics with beam expander, NA 0.85, example 13

- lens: US6876501B2/example-13
- source: US6876501B2
- example: Example 13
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
two faces correct the color error when the laser changes its wavelength. From Konica.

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
| 1 | -50.032 | 0.8 | 1.52491/56.5 | asphere |
| 2 | 4.876 | 1.5 | air | asphere |
| 3 | 10.657 | 1.2 | 1.52491/56.5 | diffractive |
| 4 | -41.661 | 3 | air | diffractive |
| 5 | 1.87 | 1.7 | 1.52491/56.5 | asphere |
| 6 | 21.104 | 0.6 | air | asphere |
| 7 | 0.916 | 1.1 | 1.52491/56.5 | asphere |
| 8 | infinity | 0.15 | air |  |
| 9 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -762.332639 | 1.04036E-03 | 3.6894E-04 | 1.26187E-04 | -2.90226E-04 | 0 | 0 | 0 |
| 2 | 1.490706 | 2.87567E-04 | 2.30977E-04 | -1.47743E-05 | -2.32832E-04 | 0 | 0 | 0 |
| 5 | -0.110336 | -6.06085E-03 | -1.28275E-03 | -5.42297E-04 | -1.00527E-04 | -3.10215E-06 | 1.39738E-08 | -8.24879E-06 |
| 6 | 105.469 | 7.29587E-03 | -1.89725E-03 | 4.80216E-04 | -2.10959E-03 | 6.07924E-04 | 0 | 0 |
| 7 | -0.193622 | 1.88729E-02 | -1.73007E-02 | 1.14561E-01 | -1.429E-01 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -9.6124E-03 | -6.0036E-04 |
| 4 | -9.2202E-03 | 1.5289E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.455 | mm | 0.00582 | printed | table 13: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 5 to 8 | 1.765 | mm | 0.0141 | printed | table 13 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 13: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.150 for the distance between the lens and the disc. The image then lies exactly
  1.000 mm in front of the printed place. Table 36 and the other examples with this objective have
  0.150, which is used here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
