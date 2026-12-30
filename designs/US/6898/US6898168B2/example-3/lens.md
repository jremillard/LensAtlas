# Blue-laser disc optics with beam expander, NA 0.85, example 3

- lens: US6898168B2/example-3
- source: US6898168B2
- example: Example 3
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Beam expander and objective for a blue-laser disc player. The light arrives parallel. The objective
has one lens and a numerical aperture of 0.85. The lens in front of it collects the light of the
laser. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: image heights up to 0.01.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.486 | 0.8 | 1.91409/23.8 |  |
| 2 | 14.729 | 1 | air |  |
| 3 | 26.278 | 1.2 | 1.50717/81.6 |  |
| 4 | -7.04 | 1 | air |  |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.225 | 2.845 | 1.52524/56.5 | asphere |
| 7 | -0.763 | 0.292 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | -0.699712 | 1.66009E-02 | 2.09051E-03 | 1.57932E-03 | 2.12509E-04 | -3.44184E-04 | 1.19417E-05 | 5.77745E-05 | 4.09189E-05 | -2.57292E-05 |
| 7 | -20.033672 | 3.31327E-01 | -8.81378E-01 | 9.65015E-01 | -4.12771E-01 | -2.52257E-04 | -1.10756E-10 | -1.68921E-11 | -2.5303E-12 | -3.70376E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | text |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -9.27 | mm | 0.0742 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 11.08 | mm | 0.0886 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 5: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
