# Blue-laser disc optics with beam expander, NA 0.85, example 8

- lens: US6898168B2/example-8
- source: US6898168B2
- example: Example 8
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
laser. Fine ring-shaped grooves on four faces correct the color error when the laser changes its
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
| 1 | -4.781 | 0.8 | 1.52524/56.5 | diffractive, asphere |
| 2 | 6.136 | 1 | air | diffractive, asphere |
| 3 | 23.371 | 1.2 | 1.52524/56.5 | diffractive, asphere |
| 4 | -5.587 | 1 | air | diffractive, asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.225 | 2.845 | 1.52524/56.5 | asphere |
| 7 | -0.763 | 0.292 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.050935 | -2.5616E-04 | 2.7394E-03 | -6.0432E-04 | -1.0412E-03 | -8.543E-04 | 0 | 0 | 0 | 0 |
| 2 | 2.6184 | 1.4026E-03 | -9.4636E-04 | -1.0317E-03 | -7.0065E-04 | 1.5929E-04 | 0 | 0 | 0 | 0 |
| 3 | 14.82 | 1.0852E-04 | -2.9939E-05 | -5.0939E-05 | 9.7674E-05 | -5.0172E-05 | 0 | 0 | 0 | 0 |
| 4 | 0.76821 | -7.7516E-04 | 2.5752E-04 | 2.1177E-04 | 2.3135E-05 | -1.8246E-05 | 0 | 0 | 0 | 0 |
| 6 | -0.699712 | 1.66009E-02 | 2.09051E-03 | 1.57932E-03 | 2.12509E-04 | -3.44184E-04 | 1.19417E-05 | 5.77745E-05 | 4.09189E-05 | -2.57292E-05 |
| 7 | -20.0337 | 3.31327E-01 | -8.81378E-01 | 9.65015E-01 | -4.12771E-01 | -2.52257E-04 | -1.10756E-10 | -1.68921E-11 | -2.5303E-12 | -3.70376E-13 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -5E-03 | 3.7218E-04 | -1.2852E-03 | 2.6841E-04 | 1.3279E-05 |
| 2 | -5E-03 | 1.2462E-03 | 1.578E-04 | 9.3292E-05 | -2.4899E-04 |
| 3 | -5E-03 | -8.2303E-05 | 6.1298E-05 | 7.9837E-05 | -5.348E-05 |
| 4 | -5E-03 | -5.1146E-04 | 6.4747E-05 | 3.7761E-05 | -1.4265E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | table 15 |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -5.54 | mm | 0.0443 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 7.42 | mm | 0.0594 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 15: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A12 of surface 3 as -0.50172. With it the light does not come together: the path
  difference on the axis is many times larger. With -5.0172e-05 it is only 0.022 waves, so the
  printed value is taken for a misprint (a term of -0.5 is far too large; the exponent -05 fits the
  sister examples 6 and 9) and corrected here.
- The table prints A10 of surface 3 as -9.7674e-05. With it the light does not come together: the
  path difference on the axis is many times larger. With 9.7674e-05 it is only 0.022 waves, so the
  printed value is taken for a misprint (the same term is positive in the sister examples 6 and 9)
  and corrected here.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
