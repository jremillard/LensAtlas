# Blue-laser disc optics with doublet coupling lens, NA 0.85, example 15

- lens: US6876501B2/example-15
- source: US6876501B2
- example: Example 15
- type: optical disc lens
- elements: 4
- surfaces: sphere, even asphere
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
from heat or from another wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.536 from surface 1.
- Stop: surface 4, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.551 | 1 | 1.91409/23.8 |  |
| 2 | 2.387 | 2.1 | 1.71548/53.2 |  |
| 3 | -5.102 | 6.464 | air | asphere |
| 4 | 1.87 | 1.7 | 1.52491/56.5 | asphere |
| 5 | 21.104 | 0.6 | air | asphere |
| 6 | 0.916 | 1.1 | 1.52491/56.5 | asphere |
| 7 | infinity | 0.15 | air |  |
| 8 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.16889E-03 | -2.26521E-04 | -1.51997E-05 | -9.99215E-06 | 0 | 0 | 0 |
| 4 | -0.110336 | -6.06085E-03 | -1.28275E-03 | -5.42297E-04 | -1.00527E-04 | 0 | 1.39738E-08 | -8.24879E-06 |
| 5 | 105.4694 | 7.29587E-03 | -1.89725E-03 | 4.80216E-04 | -2.10959E-03 | 6.07924E-04 | 0 | 0 |
| 6 | -0.193622 | 1.88729E-02 | -1.73007E-02 | 1.14561E-01 | -1.429E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.244 | mm | 0.033 | printed | table 15: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 4 to 7 | 1.765 | mm | 0.0141 | printed | table 15 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 15: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.150 for the distance between the lens and the disc. The image then lies exactly
  1.000 mm in front of the printed place. Table 36 and the other examples with this objective have
  0.150, which is used here.
- The path difference on the axis is 0.3 waves with the numbers of the table. A small misprint may
  be left in the aspheric terms. Several single changes would repair it, so none is made.
- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
