# Blue-laser disc optics with coupling lens, NA 0.85, example 4-3

- lens: US6876501B2/example-4-3
- source: US6876501B2
- example: Example 4-3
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
from heat or from another wavelength. Fine ring-shaped grooves on two faces correct the color error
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

- Object at a distance of 9.557 from surface 1.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.52491/56.5 | diffractive |
| 2 | -17.29 | 4 | air | asphere |
| 3 | infinity | 1 | 1.52491/56.5 | diffractive |
| 4 | -23.158 | 5 | air | asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.87 | 1.7 | 1.52491/56.5 | asphere |
| 7 | 21.104 | 0.6 | air | asphere |
| 8 | 0.916 | 1.1 | 1.52491/56.5 | asphere |
| 9 | infinity | 0.15 | air |  |
| 10 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.849 | 5.6259E-04 | 6.5164E-04 | -9.6165E-05 | 0 | 0 | 0 | 0 |
| 4 | -26.544 | 6.8751E-04 | 2.4489E-04 | 2.9894E-05 | 0 | 0 | 0 | 0 |
| 6 | -0.11034 | -6.0609E-03 | -1.2828E-03 | -5.423E-04 | -1.0053E-04 | -3.1022E-06 | 1.3974E-08 | -8.2488E-06 |
| 7 | 105.47 | 7.2959E-03 | -1.8973E-03 | 4.8022E-04 | -2.1096E-03 | 6.0792E-04 | 0 | 0 |
| 8 | -0.19362 | 1.8873E-02 | -1.7301E-02 | 1.1456E-01 | -1.429E-01 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -9.5885E-03 | -8.0888E-04 | -1.1868E-04 |
| 3 | -9.5292E-03 | -4.2952E-04 | -2.2554E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 79: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- US6898168B2 prints the same lens as its example 17. The places of the aspheres and grooves are
  exchanged there.
- The table was read by an AI from the text of the patent and traced before it was taken.
