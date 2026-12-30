# Blue-laser disc optics with collimator and beam expander, NA 0.85, example 13

- lens: US6898168B2/example-13
- source: US6898168B2
- example: Example 13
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

- Object at a distance of 11.45 from surface 1.
- Stop: surface 7, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.575 | 1.2 | 1.52491/56.5 | asphere |
| 2 | -9.091 | 3 | air | asphere |
| 3 | -7.656 | 0.8 | 1.52491/56.5 | asphere |
| 4 | 21.942 | 1.5 | air | asphere |
| 5 | infinity | 1.2 | 1.52491/56.5 | diffractive |
| 6 | -22.59 | 2.5 | air | diffractive |
| 7 | infinity | 0 | air | aperture stop |
| 8 | 1.194 | 2.65 | 1.52491/56.5 | asphere |
| 9 | -0.975 | 0.355 | air | asphere |
| 10 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 117.804975 | 3.2924E-03 | -1.82464E-03 | 1.40707E-03 | -6.4087E-04 | 0 | 0 | 0 | 0 | 0 |
| 2 | -6.746762 | 1.11141E-03 | 2.8288E-03 | -4.49522E-04 | -1.18579E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -19.770711 | -7.49547E-04 | 1.87767E-03 | 1.23312E-04 | 3.3358E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 105.955239 | 4.46828E-03 | -2.26237E-03 | 1.12349E-03 | 1.12686E-04 | 0 | 0 | 0 | 0 | 0 |
| 8 | -0.683354 | 1.62029E-02 | 1.54908E-03 | 2.89288E-03 | -3.67711E-04 | -3.58222E-04 | 1.48419E-04 | 1.19603E-04 | -3.02302E-05 | -1.1052E-05 |
| 9 | -21.704418 | 3.08021E-01 | -6.39499E-01 | 5.85364E-01 | -2.15623E-01 | -2.52265E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 5 | -1.0609E-02 | -6.4692E-04 |
| 6 | -1.6184E-02 | 5.9162E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 25: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
