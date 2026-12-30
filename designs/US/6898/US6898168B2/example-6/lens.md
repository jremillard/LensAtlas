# Blue-laser disc optics with beam expander, NA 0.85, example 6

- lens: US6898168B2/example-6
- source: US6898168B2
- example: Example 6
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
| 1 | -5.556 | 0.8 | 1.52524/56.5 | asphere |
| 2 | 5.279 | 1 | air | asphere |
| 3 | 12.098 | 1.2 | 1.52524/56.5 | asphere |
| 4 | -6.085 | 1 | air | diffractive, asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.225 | 2.845 | 1.52524/56.5 | asphere |
| 7 | -0.763 | 0.292 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.057258 | -1.45908E-03 | 6.5277E-03 | -2.53887E-03 | -3.22205E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | 4.07593 | 3.63395E-03 | -2.2692E-03 | -2.83908E-03 | -3.04265E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 5.32508 | 1.06266E-04 | -5.48799E-05 | 1.4747E-04 | 4.06608E-04 | -1.27769E-04 | 0 | 0 | 0 | 0 |
| 4 | 1.1373 | -1.4644E-03 | 4.4031E-04 | 2.478E-04 | 4.4028E-05 | -1.3327E-05 | 0 | 0 | 0 | 0 |
| 6 | -0.699712 | 1.66009E-02 | 2.09051E-03 | 1.57932E-03 | 2.12509E-04 | -3.44184E-04 | 1.19417E-05 | 5.77745E-05 | 4.09189E-05 | -2.57292E-05 |
| 7 | -20.0337 | 3.31327E-01 | -8.81378E-01 | 9.65015E-01 | -4.12771E-01 | -2.52257E-04 | -1.10756E-10 | -1.68921E-11 | -2.5303E-12 | -3.70376E-13 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -1E-02 | -4.9385E-04 | 2.4343E-04 | 1.1215E-04 | -2.7349E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | text |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 6.81 | mm | 0.0545 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 11: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints C4 of surface 4 as 0.00049385. With it the light does not come together: the path
  difference on the axis is many times larger. With -0.00049385 it is only 0.019 waves, so the
  printed value is taken for a misprint (the sister example 9 has the minus sign too) and corrected
  here.
- The text gives -0.503 mm for the focal length of the negative lens. The table gives -5.03 mm, so a
  decimal point is misplaced.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
