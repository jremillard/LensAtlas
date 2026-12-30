# Cinema projection lens, 60 mm

- lens: US7885008B2/lens-60-mm
- source: US7885008B2
- example: Table 5 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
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
- Stop: 26.84 behind surface 12, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260.116 | 6 | 1.6477 / 33.8 | element 1 |
| 2 | 83.104 | 13.18 | air |  |
| 3 | 279.392 | 6 | 1.497 / 81.5 | element 2 |
| 4 | 59.207 | 26.8 | air |  |
| 5 | -41.633 | 10 | 1.5168 / 64.2 | element 3 |
| 6 | -45.62 | 0.1 | air |  |
| 7 | 206.589 | 9.3 | 1.5584 / 54 | element 4 |
| 8 | -120.219 | 3.5 | air |  |
| 9 | 44.003 | 9.45 | 1.5688 / 56 | element 5 |
| 10 | 47.538 | 33.32 | air |  |
| 11 | 49.083 | 5.71 | 1.497 / 81.5 | element 6 |
| 12 | 30.177 | 69.88 | air | asphere |
| 13 | -450.881 | 15.57 | 1.5924 / 68.3 | element 7 |
| 14 | -35.655 | 21.6 | 1.6134 / 44.5 | cemented, element 8 |
| 15 | -62.146 | 11.39 | air |  |
| 16 | -995.653 | 4.94 | 1.6134 / 44.5 | element 9 |
| 17 | 56.656 | 5 | air |  |
| 18 | 65.581 | 11.7 | 1.4388 / 95 | element 10 |
| 19 | -165.829 | 0.12 | air |  |
| 20 | 84.755 | 7.7 | 1.4388 / 95 | element 11 |
| 21 | -750.449 | 12 | air |  |
| 22 | infinity | 116.5 | 1.5168 / 64.2 | plane plate |
| 23 | infinity | 3 | 1.5085 / 61.2 | cemented |
| 24 | infinity | 4.2188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 8.9E-08 | -1.7E-10 | -7E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 60 | mm | 0.3 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numbers of the surfaces in the patent: 1208, 1212, 1214, 1218, 1220, 1224, 1230, 1234, 1236, 1240,
  1242, 1246, 1256, 1260, 1264, 1266, 1270, 1272, 1276, 1278, 1282, 1294, 1296, 1298.
- The text puts the diaphragm into the long space behind the sixth negative lens and calls the lens
  telecentric on the display side. The place is calculated from that: the front focal point of the
  rear lenses.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
