# Blue-laser disc optics with coupling lens, NA 0.85, example 20

- lens: US6876501B2/example-20
- source: US6876501B2
- example: Example 20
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

- Object at a distance of 8.188 from surface 1.
- Stop: surface 3, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.395 | 1.2 | 1.52491/56.5 | asphere |
| 2 | -4.798 | 4.812 | air | asphere |
| 3 | 2.001 | 1.683 | 1.52491/56.5 | diffractive, asphere |
| 4 | 24.912 | 0.575 | air | asphere |
| 5 | 0.982 | 1.088 | 1.52491/56.5 | asphere |
| 6 | -5.337 | 0.15 | air |  |
| 7 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4336.984251 | -2.49284E-04 | -7.68502E-05 | -4.71233E-05 | -3.86475E-05 | 0 | 0 | 0 |
| 2 | -0.267984 | 1.37299E-04 | -1.86502E-05 | -2.93545E-05 | -2.15252E-05 | 0 | 0 | 0 |
| 3 | -0.10247 | -5.5646E-03 | -1.5637E-03 | -4.5919E-04 | -9.073E-05 | -4.8123E-06 | 9.7834E-06 | -3.0273E-06 |
| 4 | -354.211152 | 2.87649E-03 | 7.13128E-04 | 2.32361E-03 | -2.71692E-03 | 1.22473E-03 | 0 | 0 |
| 5 | -0.312587 | 2.15505E-02 | -3.40499E-02 | 1.20851E-01 | -1.07335E-01 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | -1.5428E-02 | -1.6716E-04 | -4.3482E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.922 | mm | 0.0157 | printed | table 20: f_OBJ+SA |
| f_obj | focal length of the objective | surfaces 3 to 6 | 1.765 | mm | 0.0141 | printed | table 20 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 20: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
