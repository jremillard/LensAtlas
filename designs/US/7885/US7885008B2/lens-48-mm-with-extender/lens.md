# Cinema projection lens, 60 mm, with focal length extender

- lens: US7885008B2/lens-48-mm-with-extender
- source: US7885008B2
- example: Table 7 in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for digital cinema with three display chips behind a long prism. With a pivoting
lens group that makes the focal length 1.25 times longer for the wide-screen format. By Jos.
Schneider Optische Werke GmbH, from the patent "Optical system for digital cinema projection".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5 behind surface 14, the middle of the space.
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
| 14 | 31.829 | 10 | air | asphere |
| 15 | -1090.064 | 2.5 | 1.5168 / 64.2 | element 8 |
| 16 | 102.356 | 0.1 | air |  |
| 17 | 46.064 | 8.9 | 1.6201 / 63.5 | element 9 |
| 18 | -117.272 | 11.667 | air |  |
| 19 | -71.852 | 2.887 | 1.8467 / 23.8 | element 10 |
| 20 | 57.079 | 1.995 | air |  |
| 21 | 72.646 | 9.251 | 1.8467 / 23.8 | element 11 |
| 22 | -61.08 | 2.5 | 1.835 / 43 | cemented, element 12 |
| 23 | -5401.582 | 23.08 | air |  |
| 24 | 460.206 | 20.57 | 1.5691 / 71.3 | element 13 |
| 25 | -41.253 | 17.34 | 1.6134 / 44.5 | cemented, element 14 |
| 26 | -66.405 | 9.269 | air |  |
| 27 | -1689.208 | 4.94 | 1.6134 / 44.5 | element 15 |
| 28 | 53.566 | 4.95 | air |  |
| 29 | 61.547 | 11.7 | 1.4339 / 95 | element 16 |
| 30 | -160.546 | 0.12 | air |  |
| 31 | 102.632 | 7.7 | 1.4339 / 95 | element 17 |
| 32 | -638.036 | 12 | air |  |
| 33 | infinity | 116.5 | 1.5168 / 64.2 | plane plate |
| 34 | infinity | 3 | 1.5085 / 61.2 | cemented |
| 35 | infinity | 4.8107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 5E-08 | -1.5E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 60 | mm | 0.3 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numbers of the surfaces in the patent: 1708, 1712, 1714, 1718, 1720, 1724, 1730, 1734, 1736, 1740,
  1742, 1746, 1748, 1752, 1756, 1760, 1762, 1766, 1768, 1772, 1774, 1778, 1782, 1784, 1788, 1792,
  1794, 1798, 17100, 17103, 17104, 17108, 17118, 17120, 17122.
- The focal length extender stands behind surface 14. It makes the focal length 1.25 times longer.
  60 mm is 1.25 times 48 mm; the headline of the table prints the focal length of the lens without
  it.
- The text says that the F-number becomes 1.25 times larger with the extender. The table prints 2.5.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
