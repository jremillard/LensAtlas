# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-6a
- source: US7230770B2
- example: Table 6A in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.67367
- f_number: 2.4
- half_field_deg: 47.4
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens for rear projection television with a flat display panel, telecentric on the
display side, with a long space inside for a folding mirror. By 3M Innovative Properties Company,
from the patent "Projection lenses having color-correcting rear lens units".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 599.369 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.3853 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 19.0716 | 23.26755 | air | asphere |
| 3 | -630.95 | 2.5 | 1.617998 / 63.3 | element 2 |
| 4 | 20.07 | 37.72846 | air |  |
| 5 | infinity | 25 | air |  |
| 6 | 58.17 | 3 | 1.805181 / 25.4 | element 3 |
| 7 | -714.8 | 11.35599 | air |  |
| 8 | infinity | 16.40409 | air | stop |
| 9 | 93.7 | 4 | 1.496998 / 81.5 | element 4 |
| 10 | -19.1 | 1 | 1.834803 / 42.7 | cemented, element 5 |
| 11 | 54.76 | 1 | air |  |
| 12 | 34.59 | 5.2 | 1.48749 / 70.2 | element 6 |
| 13 | -34.59 | 0.5 | air |  |
| 14 | 69.5 | 1.2 | 1.799512 / 42.2 | element 7 |
| 15 | 19.588 | 7.2 | 1.498 / 57.5 | cemented, element 8 |
| 16 | -67.682 | 0.2 | air |  |
| 17 | 32 | 6.22 | 1.48749 / 70.2 | element 9 |
| 18 | -64.8138 | 6 | air |  |
| 19 | infinity | 23 | 1.5168 / 64.17 | plane plate |
| 20 | infinity | 5.5 | air |  |
| 21 | infinity | 3 | 1.5094 / 64 | plane plate |
| 22 | infinity | 0.48107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.19827E-06 | 7.655854E-11 | 6.670201E-13 | -4.98929E-17 | -1.950617E-19 | 1.269622E-22 |
| 2 | -1 | 6.217412E-06 | 2.129863E-09 | 2.974131E-12 | -2.250075E-14 | 1.068665E-16 | -1.19199E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.67367 | mm | 0.02 | printed | Table 6A in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48107 | mm | 0.15 | printed | Table 6A in text.md |
| magnification | magnification | object at the printed distance | -0.0106 |  | 0.0002 | printed | Table 6A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-PHM52, 6 S-TIH6, 9 S-FPL51, 10 S-LAH55, 12 S-FSL5, 14
  S-LAH52, 15 498575, 17 S-FSL5, 19 BK7, 21 COR-7056 (number of the surface, glass behind it). The
  indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). The index of element 7 is
  printed with three decimals only (1.498), which makes the focal length 0.1 to 0.3 % shorter.
- Not in table 9: 498575, BK7, COR-7056. The plane plates are taken from glass catalogs, the index
  1.498 of element 7 from the note below the table (546.1 nm).
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
