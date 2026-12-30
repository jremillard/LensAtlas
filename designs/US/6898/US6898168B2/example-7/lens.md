# Blue-laser disc optics with beam expander, NA 0.85, example 7

- lens: US6898168B2/example-7
- source: US6898168B2
- example: Example 7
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
| 1 | -6.79 | 0.8 | 1.52524/56.5 | asphere |
| 2 | 4.293 | 1 | air | asphere |
| 3 | 6.555 | 1.2 | 1.52524/56.5 | diffractive, asphere |
| 4 | -10.777 | 1 | air | diffractive, asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.225 | 2.845 | 1.52524/56.5 | asphere |
| 7 | -0.763 | 0.292 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.634005 | -8.04474E-04 | 3.26482E-03 | -1.1078E-03 | -2.17617E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0.590931 | 1.44067E-03 | -3.12725E-03 | -2.20735E-03 | -3.12725E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0.93184 | 1.4794E-04 | -2.3068E-05 | 3.051E-04 | -4.1373E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | -1.1187E-03 | 6.8043E-04 | 3.6672E-04 | -2.5516E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.699712 | 1.66009E-02 | 2.09051E-03 | 1.57932E-03 | 2.12509E-04 | -3.44184E-04 | 1.19417E-05 | 5.77745E-05 | 4.09189E-05 | -2.57292E-05 |
| 7 | -20.0337 | 3.31327E-01 | -8.81378E-01 | 9.65015E-01 | -4.12771E-01 | -2.52257E-04 | -1.10756E-10 | -1.68921E-11 | -2.5303E-12 | -3.70376E-13 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -8E-03 | 2.6613E-04 | 7.4575E-05 | -1.5801E-04 | 4.6719E-05 |
| 4 | -8E-03 | -2.5988E-04 | 3.7767E-04 | 5.6699E-05 | -4.2627E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | table 13 |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -4.89 | mm | 0.0391 | printed | text: fN |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 13: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives 5.83 mm for the focal length of the positive lens, but the table gives 6.41 mm. The
  light comes together with the table as printed, so the number in the text is taken for the
  misprint.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
