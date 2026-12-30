# Blue-laser disc optics with beam expander, NA 0.85, example 14

- lens: US6876501B2/example-14
- source: US6876501B2
- example: Example 14
- type: optical disc lens
- elements: 4
- surfaces: sphere, even asphere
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
from a disc of another thickness, from heat or from another wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.299 | 1 | 1.66845/24.3 | asphere |
| 2 | 5.211 | 0.5 | air | asphere |
| 3 | 5.564 | 1.2 | 1.52491/56.5 |  |
| 4 | -10.751 | 3 | air |  |
| 5 | 1.87 | 1.7 | 1.52491/56.5 | asphere |
| 6 | 21.104 | 0.6 | air | asphere |
| 7 | 0.916 | 1.1 | 1.52491/56.5 | asphere |
| 8 | infinity | 0.15 | air |  |
| 9 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -59.802056 | 4.92931E-04 | 1.70031E-04 | 5.31438E-05 | -7.36216E-05 | 0 | 0 | 0 |
| 2 | 1.007642 | 1.07648E-04 | 1.32326E-04 | -1.51895E-06 | -4.81466E-05 | 0 | 0 | 0 |
| 5 | -0.110336 | -6.06085E-03 | -1.28275E-03 | -5.42297E-04 | -1.00527E-04 | -3.10215E-06 | 1.39738E-08 | -8.24879E-06 |
| 6 | 105.4694 | 7.29587E-03 | -1.89725E-03 | 4.80216E-04 | -2.10959E-03 | 6.07924E-04 | 0 | 0 |
| 7 | -0.193622 | 1.88729E-02 | -1.73007E-02 | 1.14561E-01 | -1.429E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.547 | mm | 0.00619 | printed | table 14: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 5 to 8 | 1.765 | mm | 0.0141 | printed | table 14 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 14: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
