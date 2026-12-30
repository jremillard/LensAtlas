# Blue-laser disc optics with beam expander, NA 0.85, example 12

- lens: US6898168B2/example-12
- source: US6898168B2
- example: Example 12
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
has one lens and a numerical aperture of 0.85. Part of the lenses in front of it move along the
axis. This changes how strongly the light spreads and corrects the spherical aberration that comes
from a disc of another thickness, from heat or from another wavelength. Fine ring-shaped grooves on
one face correct the color error when the laser changes its wavelength. The same optics also read a
DVD with red light. From Konica.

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
| 1 | -14.461 | 1 | 1.52491/56.5 | asphere |
| 2 | 4.468 | 4 | air | asphere |
| 3 | 5.516 | 1.5 | 1.52491/56.5 | asphere |
| 4 | infinity | 1.7 | air |  |
| 5 | infinity | -0.7 | air | aperture stop |
| 6 | 1.203 | 2.497 | 1.52491/56.5 | diffractive, asphere |
| 7 | -1.207 | 0.377 | air | asphere |
| 8 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -303.128595 | 7.08268E-03 | -1.89289E-02 | 1.90213E-02 | -2.71581E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | 3.803233 | 5.8895E-03 | -1.67364E-02 | 1.13657E-02 | 6.1586E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.637827 | -3.9583E-03 | 1.15426E-03 | -5.43755E-04 | 8.85518E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.68335 | 1.6203E-02 | 1.5491E-03 | 2.8929E-03 | -3.6771E-04 | -3.5822E-04 | 1.4842E-04 | 1.196E-04 | -3.023E-05 | -1.1052E-05 |
| 7 | -26.275787 | 2.91992E-01 | -5.13328E-01 | 4.15634E-01 | -1.37436E-01 | -2.52265E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1.1002E-02 | -1.9824E-03 | 3.368E-04 | -9.6881E-05 | -4.2391E-04 | 2.2319E-04 | -2.3482E-05 | -9.2757E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 6 to 7 | 1.765 | mm | 0.0141 | printed | table 23 |
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -6.39 | mm | 0.0511 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 10.51 | mm | 0.0841 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 23: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses the lens also with red light of 0.655 um for discs with a layer of 0.6 mm (DVD,
  numerical aperture 0.65), and the spaces are others: see the table in the text. Only the blue
  light is written here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
