# Cinema projection lens, 48 mm

- lens: US7885008B2/lens-48-mm
- source: US7885008B2
- example: Table 3 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for digital cinema with three display chips behind a long prism. By Jos. Schneider
Optische Werke GmbH, from the patent "Optical system for digital cinema projection".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 24.77 behind surface 14, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.648 | 7.55 | 1.7552 / 27.5 | element 1 |
| 2 | 91.484 | 10 | air |  |
| 3 | 313.438 | 6 | 1.4339 / 95 | element 2 |
| 4 | 74.331 | 25 | air |  |
| 5 | -1689.208 | 6 | 1.4339 / 95 | element 3 |
| 6 | 72.538 | 37 | air |  |
| 7 | -346.584 | 25 | 1.4875 / 70.4 | element 4 |
| 8 | -77.586 | 16.377 | air |  |
| 9 | 45.62 | 5.3 | 1.4339 / 95 | element 5 |
| 10 | 45.62 | 5 | air |  |
| 11 | 64.828 | 7.45 | 1.5584 / 54 | element 6 |
| 12 | 155.028 | 25.757 | air |  |
| 13 | 82.972 | 5.72 | 1.4339 / 95 | element 7 |
| 14 | 31.829 | 72.88 | air | asphere |
| 15 | 460.206 | 20.57 | 1.5691 / 71.3 | element 8 |
| 16 | -41.253 | 17.34 | 1.6134 / 44.5 | cemented, element 9 |
| 17 | -66.405 | 9.269 | air |  |
| 18 | -1689.208 | 4.94 | 1.6134 / 44.5 | element 10 |
| 19 | 53.566 | 4.95 | air |  |
| 20 | 61.547 | 11.7 | 1.4339 / 95 | element 11 |
| 21 | -160.546 | 0.12 | air |  |
| 22 | 102.632 | 7.7 | 1.4339 / 95 | element 12 |
| 23 | -638.036 | 12 | air |  |
| 24 | infinity | 116.5 | 1.5168 / 64.2 | plane plate |
| 25 | infinity | 3 | 1.5085 / 61.2 | cemented |
| 26 | infinity | 4.7819 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 5E-08 | -1.5E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 48 | mm | 0.24 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numbers of the surfaces in the patent: 708, 712, 714, 718, 720, 724, 730, 734, 736, 740, 742, 746,
  748, 752, 756, 760, 764, 766, 770, 772, 776, 778, 782, 794, 796, 798.
- The text puts the diaphragm into the long space behind the sixth negative lens and calls the lens
  telecentric on the display side. The place is calculated from that: the front focal point of the
  rear lenses.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
