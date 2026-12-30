# Blue-laser disc optics with beam expander, NA 0.85, example 5

- lens: US6898168B2/example-5
- source: US6898168B2
- example: Example 5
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
| 1 | -8.096 | 1 | 1.61949/30.0 | asphere |
| 2 | 8.634 | 2.367 | air | asphere |
| 3 | 11.647 | 1.5 | 1.52524/56.5 | asphere |
| 4 | -8.791 | 1.8 | air | asphere |
| 5 | infinity | -0.8 | air | aperture stop |
| 6 | 1.979 | 4.322 | 1.52524/56.5 | diffractive, asphere |
| 7 | -1.853 | 0.684 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.849544 | 2.60023E-04 | -1.81862E-05 | -5.43678E-05 | -4.51719E-06 | -4.84352E-07 | 0 | 0 | 0 | 0 |
| 2 | -1.512 | -2.95477E-04 | -6.00121E-05 | -9.38876E-07 | -9.20091E-06 | -4.37732E-07 | 0 | 0 | 0 | 0 |
| 3 | -1.41587 | -1.44673E-04 | -9.36888E-06 | 6.82686E-07 | 1.03613E-07 | 1.93933E-09 | -5.32563E-09 | 0 | 0 | 0 |
| 4 | -0.616512 | 1.03046E-04 | 2.00275E-06 | -8.66334E-07 | 1.56881E-07 | -1.06594E-08 | 1.06582E-09 | 0 | 0 | 0 |
| 6 | -0.7775 | 4.5296E-03 | -1.0331E-04 | 1.543E-04 | -7.9387E-06 | -2.7124E-06 | -3.5162E-09 | 9.0261E-08 | 6.0459E-09 | -1.7929E-09 |
| 7 | -23.1402 | 5.47424E-02 | -3.25565E-02 | 8.11386E-03 | -8.45883E-04 | 6.59378E-05 | -1.21099E-06 | -2.46113E-06 | -1.12315E-06 | 9.53156E-11 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 | C18 | C20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | -5.8826E-07 | -2.4794E-04 | -8.688E-05 | 1.6795E-05 | -4.0017E-07 | -5.6967E-07 | -9.9524E-08 | 2.4037E-08 | 3.4648E-09 | -5.1849E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_neg | focal length of the negative lens | surfaces 1 to 2 | -6.59 | mm | 0.0527 | printed | text: fN |
| f_pos | focal length of the positive lens | surfaces 3 to 4 | 9.85 | mm | 0.0788 | printed | text: fP |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.015 | printed | table 9: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives 3.011 mm for the focal length of the objective, but the table gives 2.979 mm. The
  image lies 0.013 mm in front of the printed place and the path difference on the axis is 0.6
  waves. No single misprint explains both, so the table is left as printed.
- The patent uses the lens also with red light of 0.655 um for discs with a layer of 0.6 mm (DVD,
  numerical aperture 0.65), and the spaces are others: see the table in the text. Only the blue
  light is written here.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- Field: the patent prints the wavefront error for image heights of 0 and 10 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
