# Blue-laser disc optics with coupling lens, NA 0.85, example 2-7

- lens: US6876501B2/example-2-7
- source: US6876501B2
- example: Example 2-7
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

- Object at a distance of 17.75 from surface 1.
- Stop: surface 3, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.97 | 1.5 | 1.52491/56.5 |  |
| 2 | -12.384 | 9 | air | asphere |
| 3 | infinity | 0 | air | aperture stop |
| 4 | 2.953 | 3 | 1.52491/56.5 | diffractive, asphere |
| 5 | 5.976 | 0.1 | air | asphere |
| 6 | 1.011 | 1.4 | 1.52491/56.5 | asphere |
| 7 | infinity | 0.3 | air |  |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.89215 | 1.0356E-04 | 8.693E-06 | -7.3498E-07 | 0 | 0 | 0 | 0 |
| 4 | -0.063192 | -7.7232E-04 | 2.42E-04 | -4.1549E-04 | 6.8221E-05 | 1.1138E-06 | -1.7818E-06 | -2.5842E-07 |
| 5 | 16.899 | 5.1926E-03 | -1.1963E-02 | 1.8176E-04 | 2.3778E-03 | -1.8838E-03 | 0 | 0 |
| 6 | -0.75159 | 8.131E-02 | -9.9418E-03 | 7.0926E-02 | -2.1891E-02 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -1.3497E-02 | -1.7632E-04 | -2.9244E-04 | 1.1828E-04 | -2.5259E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 4 to 7 | 2.2 | mm | 0.0176 | printed | table 46 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 54: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The path difference on the axis is 0.16 waves with the numbers of the table. A small misprint may
  be left in the aspheric terms. Several single changes would repair it, so none is made.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
