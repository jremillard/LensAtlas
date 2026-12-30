# Blue-laser disc optics with coupling lens, NA 0.85, example 5-6

- lens: US6876501B2/example-5-6
- source: US6876501B2
- example: Example 5-6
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
of 0.85. The lens in front of it collects the light of the laser. Fine ring-shaped grooves on two
faces correct the color error when the laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at a distance of 8.747 from surface 1.
- Stop: surface 3, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.52491/56.5 | diffractive |
| 2 | -8.023 | 9 | air | diffractive, asphere |
| 3 | infinity | 0 | air | aperture stop |
| 4 | 1.495 | 3.42 | 1.52491/56.5 | asphere |
| 5 | -1.079 | 0.405 | air | asphere |
| 6 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.2042E-04 | 8.8017E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.68372 | 8.206E-03 | 8.9539E-04 | 2.0706E-04 | 1.5169E-04 | -5.5781E-05 | -6.4051E-07 | 6.3232E-06 | -5.5076E-07 | -1.8235E-07 |
| 5 | -20.952 | 2.1572E-01 | -3.4704E-01 | 2.5518E-01 | -7.5892E-02 | 5.5326E-05 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -2.2191E-02 | -3.8575E-03 | 9.2001E-04 | -1.4435E-04 | 6.5823E-06 |
| 2 | 0E+00 | 3.0446E-03 | -1.0088E-03 | 6.2191E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 4 to 5 | 2.2 | mm | 0.0176 | printed | table 88 |
| f_coupling | focal length of the coupling lens | surfaces 1 to 2 | 9.35 | mm | 0.0748 | printed | table 88 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 94: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The table was read by an AI from the text of the patent and traced before it was taken.
