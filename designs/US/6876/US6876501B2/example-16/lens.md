# Blue-laser disc optics with coupling lens, NA 0.85, example 16

- lens: US6876501B2/example-16
- source: US6876501B2
- example: Example 16
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Optics between a blue laser diode and the disc. The objective has two lenses and a numerical
aperture of 0.85. Part of the lenses in front of it move along the axis. This changes how strongly
the light spreads and corrects the spherical aberration that comes from a disc of another thickness,
from heat or from another wavelength. Fine ring-shaped grooves on one face correct the color error
when the laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at a distance of 11.56 from surface 1.
- Stop: surface 3, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.52491/56.5 | diffractive |
| 2 | -11.252 | 5 | air | asphere |
| 3 | 1.87 | 1.7 | 1.52491/56.5 | asphere |
| 4 | 21.104 | 0.6 | air | asphere |
| 5 | 0.916 | 1.1 | 1.52491/56.5 | asphere |
| 6 | infinity | 0.15 | air |  |
| 7 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.326573 | 1.49622E-04 | -1.15965E-05 | 3.86094E-06 | -3.99163E-07 | 0 | 0 | 0 |
| 3 | -0.110336 | -6.06085E-03 | -1.28275E-03 | -5.42297E-04 | -1.00527E-04 | -3.10215E-06 | 1.39738E-08 | -8.24879E-06 |
| 4 | 105.4694 | 7.29587E-03 | -1.89725E-03 | 4.80216E-04 | -2.10959E-03 | 6.07924E-04 | 0 | 0 |
| 5 | -0.193622 | 1.88729E-02 | -1.73007E-02 | 1.14561E-01 | -1.429E-01 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -1.9039E-02 | -5.4751E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.159 | mm | 0.0126 | printed | table 16: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 3 to 6 | 1.765 | mm | 0.0141 | printed | table 16 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 16: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.150 for the distance between the lens and the disc. The image then lies exactly
  1.000 mm in front of the printed place. Table 36 and the other examples with this objective have
  0.150, which is used here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
