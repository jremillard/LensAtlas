# Blue-laser disc optics with coupling lens, NA 0.85, example 4-4

- lens: US6876501B2/example-4-4
- source: US6876501B2
- example: Example 4-4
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

- Object at a distance of 8 from surface 1.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.213 | 0.8 | 1.52491/56.5 | asphere |
| 2 | 10.615 | 5 | air | asphere |
| 3 | infinity | 1 | 1.52491/56.5 | diffractive |
| 4 | -8.47 | 5 | air | asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.944 | 1.7 | 1.52491/56.5 | diffractive, asphere |
| 7 | 32.238 | 0.6 | air | asphere |
| 8 | 0.959 | 1.1 | 1.52491/56.5 | asphere |
| 9 | -6.676 | 0.15 | air |  |
| 10 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1839.4 | -4.6322E-03 | -2.1863E-03 | -3.0571E-02 | 0 | 0 | 0 | 0 |
| 2 | -42.244 | -2.1729E-04 | -7.3557E-03 | -1.4106E-02 | 0 | 0 | 0 | 0 |
| 4 | 0.3737 | -7.5808E-04 | 6.2516E-05 | -1.3333E-05 | 5.552E-06 | 0 | 0 | 0 |
| 6 | -0.10167 | -6.3824E-03 | -1.0712E-03 | -3.8459E-04 | -8.7158E-05 | 2.9718E-06 | 8.3886E-06 | -4.1865E-06 |
| 7 | -347.28 | 3.1109E-03 | 8.4223E-04 | 2.794E-03 | -2.6177E-03 | 1.0154E-03 | 8.3886E-06 | -4.1865E-06 |
| 8 | -0.29075 | 2.0673E-02 | -2.2747E-02 | 1.1245E-01 | -9.7095E-02 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -1.3723E-02 | 6.4381E-04 |
| 6 | -6.3411E-03 | -9.0875E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 81: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the last lens face as flat. Examples 7, 18, 19 and 21 have the same objective
  with a radius of -6.676. Only with it does the light come together (path difference 0.01 instead
  of 3 waves), so it is used here.
- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- US6898168B2 prints the same lens as its example 18.
- The table was read by an AI from the text of the patent and traced before it was taken.
