# Blue-laser disc optics with coupling lens, NA 0.85, example 5-1

- lens: US6876501B2/example-5-1
- source: US6876501B2
- example: Example 5-1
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
of 0.85. The lens in front of it collects the light of the laser. Fine ring-shaped grooves on one
face correct the color error when the laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at a distance of 11.62 from surface 1.
- Stop: surface 3, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.623 | 1.2 | 1.52491/56.5 | diffractive |
| 2 | -13.188 | 9 | air | asphere |
| 3 | infinity | 0 | air | aperture stop |
| 4 | 1.194 | 2.65 | 1.52491/56.5 | asphere |
| 5 | -0.975 | 0.355 | air | asphere |
| 6 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2.1216 | 1.2133E-03 | 6.4151E-05 | -2.518E-05 | 4.1328E-06 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.68335 | 1.6203E-02 | 1.5491E-03 | 2.8929E-03 | -3.67711E-04 | -3.5822E-04 | 1.4842E-04 | 1.196E-04 | -3.023E-05 | -1.1052E-05 |
| 5 | -21.704 | 3.0802E-01 | -6.395E-01 | 5.8536E-01 | -2.1562E-01 | -2.5227E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -2.7188E-02 | -6.2483E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 4 to 5 | 1.765 | mm | 0.0141 | printed | table 88 |
| f_coupling | focal length of the coupling lens | surfaces 1 to 2 | 12 | mm | 0.096 | printed | table 88 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 89: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A10 of surface 4 as -0.00035771. The same objective is printed in other examples
  of this patent with -0.000367711, and only with that value does the light come together. The value
  is corrected here.
- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The table was read by an AI from the text of the patent and traced before it was taken.
