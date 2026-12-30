# Blue-laser disc optics with beam expander, NA 0.85, example 1

- lens: US6898168B2/example-1
- source: US6898168B2
- example: Example 1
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
| 1 | -604.711 | 0.8 | 1.91409/23.8 |  |
| 2 | 7.532 | 1 | air |  |
| 3 | 8.122 | 1.2 | 1.50717/81.6 |  |
| 4 | -11.199 | 1 | air |  |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.233 | 2.688 | 1.52524/56.5 | diffractive, asphere |
| 7 | -0.931 | 0.334 | air | asphere |
| 8 | infinity | 0.1 | 1.51949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | -0.6844 | 1.7085E-02 | 2.4417E-03 | 1.4011E-03 | 3.9966E-04 | -2.0375E-04 | 1.8903E-05 | 2.6231E-05 | 2.3047E-05 | -1.4976E-05 |
| 7 | -22.173426 | 3.45477E-01 | -8.21245E-01 | 8.90651E-01 | -3.91613E-01 | -2.52257E-04 | -1.09061E-10 | -1.66822E-11 | -2.5047E-12 | -3.70377E-13 |

| surface | C2 |
|---|---|
| 6 | -7.0001E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | text |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -8.13 | mm | 0.065 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 9.48 | mm | 0.0758 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 1: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
