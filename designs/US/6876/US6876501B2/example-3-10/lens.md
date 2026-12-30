# Blue-laser disc optics with doublet coupling lens, NA 0.85, example 3-10

- lens: US6876501B2/example-3-10
- source: US6876501B2
- example: Example 3-10
- type: optical disc lens
- elements: 4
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
when the laser changes its wavelength. The same optics also read a DVD with red light. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at a distance of 6.528 from surface 1.
- Stop: surface 4, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99.296 | 1 | 1.91409/23.8 |  |
| 2 | 3.423 | 2.1 | 1.71548/53.2 |  |
| 3 | -4.319 | 5.472 | air | asphere |
| 4 | 2.479 | 1.36 | 1.52491/56.5 | diffractive, asphere |
| 5 | 36.391 | 0.494 | air | asphere |
| 6 | 1.02 | 1.083 | 1.52491/56.5 | asphere |
| 7 | infinity | 0.484 | air |  |
| 8 | infinity | 0.1 | 1.6195/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.174134 | -8.34473E-05 | -9.28688E-05 | 3.42877E-10 | 0 |
| 4 | -0.14947 | -8.1974E-03 | -1.3168E-03 | -2.4204E-03 | -2.7064E-04 |
| 5 | -636.960794 | 3.44875E-03 | -8.19356E-03 | -4.30397E-03 | 1.38561E-03 |
| 6 | -0.356004 | 3.22674E-02 | -3.74793E-02 | 2.53643E-02 | -1.17646E-02 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | 0E+00 | -9.8787E-04 | -5.8176E-04 | -5.1035E-04 | 1.9833E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.329 | mm | 0.0133 | printed | table 69: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 4 to 7 | 1.765 | mm | 0.0141 | printed | table 69 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 69: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A6 of surface 6 as 0.0374793. The same objective is printed in other examples of
  this patent with -0.0374793, and only with that value does the light come together. The value is
  corrected here.
- The patent uses the lens also with red light of 0.655 um for discs with a layer of 0.6 mm (DVD,
  numerical aperture 0.65). The indexes are then 1.50641 for 1.52491, 1.57654 for 1.6195, 1.68962
  for 1.71548, 1.83665 for 1.91409, and the spaces are others: see the table in the text. Only the
  blue light is written here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
