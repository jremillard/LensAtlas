# Blue-laser disc optics with beam expander, NA 0.85, example 11

- lens: US6898168B2/example-11
- source: US6898168B2
- example: Example 11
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
laser. Fine ring-shaped grooves on one face correct the color error when the laser changes its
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
| 1 | -11.505 | 0.8 | 1.52491/56.5 | asphere |
| 2 | 7.202 | 3 | air | asphere |
| 3 | infinity | 1.2 | 1.52491/56.5 |  |
| 4 | -6.458 | 3 | air |  |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.258 | 2.62 | 1.52491/56.5 | diffractive, asphere |
| 7 | -1.023 | 0.33 | air | asphere |
| 8 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -47.861166 | 4.01592E-03 | 2.90627E-03 | 6.94294E-04 | -4.93101E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | 11.392515 | 2.73496E-03 | 2.38867E-03 | -8.6487E-04 | -3.24593E-03 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.70631 | 1.8891E-02 | -1.2594E-03 | 4.3129E-03 | -3.1523E-04 | -8.1023E-04 | 6.1785E-05 | 1.7038E-04 | -7.7915E-06 | -1.8397E-05 |
| 7 | -32.230932 | 2.02088E-01 | -3.95843E-01 | 2.86204E-01 | -7.15179E-02 | -2.52269E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 6 | -1.7601E-02 | -2.3203E-03 | -2.1692E-04 | -2.4765E-05 | -9.4777E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | table 21 |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -8.32 | mm | 0.0666 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 12.3 | mm | 0.0984 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 21: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
