# Blue-laser disc optics with coupling lens, NA 0.85, example 5-7

- lens: US6876501B2/example-5-7
- source: US6876501B2
- example: Example 5-7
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
aperture of 0.85. The lens in front of it collects the light of the laser. Fine ring-shaped grooves
on two faces correct the color error when the laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the second
  order.

## System

- Object at a distance of 5.178 from surface 1.
- Stop: surface 7, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.53020/64.1 | window of the laser |
| 2 | infinity | 5 | air |  |
| 3 | infinity | 6 | 1.53020/64.1 | polarizing beam splitter |
| 4 | infinity | 5 | air |  |
| 5 | -27.22 | 1.2 | 1.52491/56.5 | diffractive |
| 6 | -20.66 | 10 | air | diffractive |
| 7 | infinity | 0 | air | aperture stop |
| 8 | 2.074 | 2.4 | 1.52491/56.5 | asphere |
| 9 | 8.053 | 0.1 | air | asphere |
| 10 | 0.863 | 1.1 | 1.52491/56.5 | asphere |
| 11 | infinity | 0.24 | air |  |
| 12 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | -0.12955 | -3.7832E-03 | 5.1667E-04 | -1.178E-03 | -2.0628E-04 | 2.5941E-05 | 1.4917E-04 | -5.1578E-05 |
| 9 | 47.554 | 1.3641E-02 | -2.9201E-02 | -9.3339E-03 | 3.3011E-02 | -2.2626E-02 | 0 | 0 |
| 10 | -0.71425 | 1.3647E-01 | -5.3414E-02 | 3.0269E-01 | -1.6898E-01 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 5 | -1.12788E-02 | -8.5742E-06 |
| 6 | -1.07214E-02 | -1.05548E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 8 to 11 | 1.765 | mm | 0.0141 | printed | table 88 |
| f_coupling | focal length of the coupling lens | surfaces 5 to 6 | 20 | mm | 0.16 | printed | table 88 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 95: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 88 says that the grooves are used in the second order. The coefficients of the table are
  therefore multiplied by 2 here. The focal length of the coupling lens and the image fit only then.
  The index of the last lens is missing in the table; it is taken from example 5-3, which has the
  same objective.
- The table was read by an AI from the text of the patent and traced before it was taken.
