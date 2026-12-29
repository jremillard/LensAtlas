# Small zoom lens for an electronic camera, 4-8 mm, F/1.8-2.3

- lens: US5745301A/table-8
- source: US5745301A
- example: Table 8, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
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
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | v1 | v2 | bf |
|---|---|---|---|---|---|---|
| 1 | 3.99991 | 1.8 | 34.5 | 7.844 | 0.384 | 3.11468 |
| 2 | 7.99984 | 2.3 | 18.9 | 2.847 | 5.38 | 3.11493 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4213 | 4.14796 | POLYCARB |  |
| 2 | 2.5363 | v1 | air | asphere |
| 3 | 6.4257 | 3.63 | ACRYLIC | asphere |
| 4 | infinity | 1.87 | ACRYLIC | stop, inside the lens |
| 5 | -5.374 | v2 | air |  |
| 6 | 4.9351 | 2.62 | ACRYLIC | asphere |
| 7 | -2.6931 | 0.02 | air | asphere |
| 8 | -2.485 | 1.45 | POLYCARB | asphere |
| 9 | 14.9612 | bf | air | asphere |

Index at 546.1 nm: POLYCARB 1.5901, ACRYLIC 1.49354.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1 | 4.7387E-03 | 2.0774E-04 | 4.0578E-05 | -1.7764E-06 | -2.9975E-07 | 6.5544E-08 |
| 3 | 0 | -4.9014E-04 | -7.3601E-05 | -1.6738E-07 | -9.227E-07 | -1.8249E-07 | 6.9122E-08 |
| 6 | 0 | -1.6121E-03 | 8.8969E-05 | -4.9125E-05 | -5.4489E-06 | 1.2664E-07 | -2.1226E-08 |
| 7 | -1 | -1.7529E-03 | 4.6796E-05 | 3.3765E-05 | 4.3332E-06 | 7.0086E-08 | 2.8772E-08 |
| 8 | -1 | 1.798E-03 | 2.3259E-04 | 1.4868E-05 | 1.5478E-06 | 6.0858E-07 | 5.8231E-08 |
| 9 | 0 | 4.7626E-03 | -2.8658E-04 | 2.9452E-05 | 1.0259E-05 | -7.7642E-08 | -3.8091E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99991 | mm | 0.01 | printed | Table 8 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 3.11468 | mm | 0.02 | printed | Table 8 |
| f_2 | focal length | position 2 | 7.99984 | mm | 0.01599968 | printed | Table 8 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 3.11493 | mm | 0.04 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table says "- k" for the column of the conic constants. The number is used as the usual K, and
  the printed focal lengths and image distances follow from it on the axis only.
- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- Stop: the patent places it inside the lens, 3.63 mm behind its front.
- The table was read by an AI from the text of the patent and traced before it was taken.
