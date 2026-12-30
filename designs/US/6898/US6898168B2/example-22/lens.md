# Blue-laser disc optics with coupling lens, NA 0.85, example 22

- lens: US6898168B2/example-22
- source: US6898168B2
- example: Example 22
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Optics between a blue laser diode and the disc. The objective has one lens and a numerical aperture
of 0.85. Part of the lenses in front of it move along the axis. This changes how strongly the light
spreads and corrects the spherical aberration that comes from a disc of another thickness, from heat
or from another wavelength. Fine ring-shaped grooves on two faces correct the color error when the
laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at a distance of 6 from surface 1.
- Stop: surface 3, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -226.959 | 1.2 | 1.52491/56.5 | diffractive, asphere |
| 2 | -6.733 | 5 | air | diffractive, asphere |
| 3 | 1.194 | 2.65 | 1.52491/56.5 | asphere |
| 4 | -0.975 | 0.355 | air | asphere |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0245E-02 | 9.665E-04 | -5.9104E-04 | 8.9735E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.3181 | 1.5848E-03 | 8.6137E-04 | -2.0117E-04 | 1.3168E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.683354 | 1.62029E-02 | 1.54908E-03 | 2.89288E-03 | -3.67711E-04 | -3.58222E-04 | 1.48419E-04 | 1.19603E-04 | -3.02302E-05 | -1.1052E-05 |
| 4 | -21.704418 | 3.08021E-01 | -6.39499E-01 | 5.85364E-01 | -2.15623E-01 | -2.52265E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -2.2967E-02 | 2.1037E-03 |
| 2 | -1.7113E-02 | 8.2815E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 44: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A12 of surface 4 as -0.252265. The same objective is printed in other examples of
  this patent with -0.000252265, and only with that value does the light come together. The value is
  corrected here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
