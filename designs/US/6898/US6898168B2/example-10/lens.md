# Blue-laser disc optics with beam expander, NA 0.85, example 10

- lens: US6898168B2/example-10
- source: US6898168B2
- example: Example 10
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Beam expander and objective for a blue-laser disc player. The light arrives parallel. The objective
has one lens and a numerical aperture of 0.85. The lens in front of it collects the light of the
laser. Fine ring-shaped grooves on two faces correct the color error when the laser changes its
wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: image heights up to 0.01.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.882 | 0.8 | 1.66845/24.3 | asphere |
| 2 | 7.461 | 1.5 | air | asphere |
| 3 | 7.218 | 1.2 | 1.52491/56.5 | diffractive |
| 4 | infinity | 2.5 | air | diffractive |
| 5 | infinity | -1 | air | aperture stop |
| 6 | 1.194 | 2.65 | 1.52491/56.5 | asphere |
| 7 | -0.975 | 0.355 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -180.985319 | 2.13341E-03 | -3.09153E-04 | -9.23446E-04 | 4.34595E-04 | 0 | 0 | 0 | 0 | 0 |
| 2 | 6.460482 | 3.03589E-03 | -1.27523E-03 | -6.61011E-04 | 3.54629E-04 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.683354 | 1.62029E-02 | 1.54908E-03 | 2.89288E-03 | -3.67711E-04 | -3.58222E-04 | 1.48419E-04 | 1.19603E-04 | -3.02302E-05 | -1.1052E-05 |
| 7 | -21.704418 | 3.08021E-01 | -6.39499E-01 | 5.85364E-01 | -2.15623E-01 | -2.52265E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -6.788E-03 | -1.2066E-04 |
| 4 | -9.7794E-03 | 5.1838E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | table 19 |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -7.78 | mm | 0.0622 | printed | text: fN |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 19: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives 9.95 mm for the focal length of the positive lens, but the table gives 9.57 mm. The
  light comes together with the table as printed, so the number in the text is taken for the
  misprint.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
