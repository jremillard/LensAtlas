# Blue-laser disc optics with beam expander, NA 0.85, example 9

- lens: US6898168B2/example-9
- source: US6898168B2
- example: Example 9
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
| 1 | -4.94 | 0.8 | 1.61949/30.0 | asphere |
| 2 | 5.707 | 1 | air | asphere |
| 3 | 8.857 | 1.2 | 1.52524/56.5 | asphere |
| 4 | -5.57 | 1 | air | diffractive, asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.225 | 2.845 | 1.52524/56.5 | asphere |
| 7 | -0.763 | 0.292 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.747423 | -1.05216E-03 | 1.83191E-03 | -7.42838E-04 | -1.8234E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0.205271 | 2.17539E-04 | -1.28316E-03 | -8.89776E-04 | -4.69136E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.16167 | 2.41421E-04 | -1.36517E-05 | 5.39496E-05 | 3.14626E-05 | -4.79376E-05 | 0 | 0 | 0 | 0 |
| 4 | 0.12541 | -1.4163E-04 | 1.3196E-04 | 7.6296E-05 | -3.7917E-06 | -2.3746E-05 | 0 | 0 | 0 | 0 |
| 6 | -0.699712 | 1.66009E-02 | 2.09051E-03 | 1.57932E-03 | 2.12509E-04 | -3.44184E-04 | 1.19417E-05 | 5.77745E-05 | 4.09189E-05 | -2.57292E-05 |
| 7 | -20.0337 | 3.31327E-01 | -8.81378E-01 | 9.65015E-01 | -4.12771E-01 | -2.52257E-04 | -1.10756E-10 | -1.68921E-11 | -2.5303E-12 | -3.70376E-13 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -1E-02 | -5.6488E-05 | 6.3393E-05 | 6.6215E-05 | -4.8027E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | table 17 |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -4.15 | mm | 0.0332 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 5.91 | mm | 0.0473 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 17: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The path difference on the axis is 0.33 waves with the numbers of the table. A small misprint may
  be left in the aspheric terms. Several single changes would repair it, so none is made.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
