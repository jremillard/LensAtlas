# Small zoom lens for an electronic camera, 3.81-6.49 mm, F/2.8

- lens: US5745301A/table-1
- source: US5745301A
- example: Table 1, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: infinity
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A small zoom lens for electronic cameras, such as those for video calls and for photographing
documents, by Benopcon, from the patent "Variable power lens systems for producing small images".
The first group spreads the light, the second collects it, and their distance changes the focal
length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | v1 | v2 | bf |
|---|---|---|---|---|---|---|
| 1 | 3.80557 | 2.8 | 32 | 6.123 | 0 | 3.52208 |
| 2 | 4.89295 | 2.8 | 23 | 4.484 | 1.2 | 3.90117 |
| 3 | 6.49324 | 2.8 | 19 | 2.736 | 2.026 | 4.82045 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6068 | 2.94249 | SK5 | asphere |
| 2 | 2.8047 | v1 | air |  |
| 3 | 2.7212 | 3.09514 | FK5 |  |
| 4 | 9.2271 | v2 | air | asphere |
| 5 | 4.869 | 2.53252 | SK5 | asphere |
| 6 | 127.0755 | bf | air |  |

Index at 546.1 nm: SK5 1.59142, FK5 1.48914.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5125E-04 | 6.0814E-06 | 1.3343E-07 | -1.1696E-10 | -1.8823E-11 | 0 |
| 4 | -1 | 9.1628E-03 | 1.4307E-03 | 3.3105E-04 | 1.5987E-04 | 2.5426E-06 | 7.5636E-06 |
| 5 | 0 | -6.5629E-03 | 2.1341E-03 | 8.2481E-04 | -3.0731E-04 | -2.7285E-04 | 6.4932E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.80557 | mm | 0.01 | printed | Table 1 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 3.52208 | mm | 0.02 | printed | Table 1 |
| f_2 | focal length | position 2 | 4.89295 | mm | 0.01 | printed | Table 1 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 3.90117 | mm | 0.02 | printed | Table 1 |
| f_3 | focal length | position 3 | 6.49324 | mm | 0.01298648 | printed | Table 1 |
| bf_3 | paraxial image from the last surface of the table | position 3 | 4.82045 | mm | 0.02 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table says "- k" for the column of the conic constants. The number is used as the usual K, and
  the printed focal lengths and image distances follow from it on the axis only.
- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
