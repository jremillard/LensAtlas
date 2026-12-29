# Small zoom lens for an electronic camera, 4-8 mm, F/1.8-2.5

- lens: US5745301A/table-9
- source: US5745301A
- example: Table 9, in text.md
- type: zoom lens
- elements: 3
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | v1 | v2 | bf |
|---|---|---|---|---|---|---|
| 1 | 4.00007 | 1.8 | 38 | 6.974 | 0.311 | 1.76484 |
| 2 | 7.99927 | 2.5 | 18 | 2.269 | 5.016 | 1.76473 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.7205 | 7.27585 | STYRENE | asphere |
| 2 | 3.2659 | v1 | air |  |
| 3 | 6.2738 | 4.20811 | ACRYLIC | asphere |
| 4 | -5.3778 | 1.73 | air | asphere |
| 5 | infinity | v2 | air | stop |
| 6 | 3.608 | 1.44262 | ACRYLIC | asphere |
| 7 | 5.4227 | 1.16042 | air | asphere |
| 8 | -5.4227 | 1.44262 | ACRYLIC | asphere |
| 9 | -3.608 | bf | air | asphere |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0654E-04 | -1.6347E-06 | 4.8346E-08 | -4.1311E-10 | -6.4586E-13 | 2.5285E-14 |
| 3 | 0 | -1.651E-03 | 2.2595E-04 | -8.7853E-05 | 3.8498E-06 | 9.6269E-07 | -7.2923E-08 |
| 4 | 0 | -1.1892E-03 | -1.9645E-04 | 1.1723E-04 | -9.3873E-06 | -2.5734E-06 | 2.9434E-07 |
| 6 | 0 | -3.8633E-03 | -4.5747E-04 | 2.0174E-05 | -3.203E-06 | -1.0994E-06 | -9.8583E-08 |
| 7 | 0 | -1.4714E-03 | -1.6908E-04 | -7.8496E-05 | -6.8306E-06 | -2.5379E-07 | 1.0984E-07 |
| 8 | 0 | -1.4714E-03 | 1.6908E-04 | 7.8496E-05 | 6.8306E-06 | 2.5379E-07 | -1.0984E-07 |
| 9 | 0 | 3.8633E-03 | 4.5747E-04 | -2.0174E-05 | 3.203E-06 | 1.0994E-06 | 9.8583E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.00007 | mm | 0.01 | printed | Table 9 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 1.76484 | mm | 0.14 | printed | Table 9 |
| f_2 | focal length | position 2 | 7.99927 | mm | 0.01599854 | printed | Table 9 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 1.76473 | mm | 0.18 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table says "- k" for the column of the conic constants. The number is used as the usual K, and
  the printed focal lengths and image distances follow from it on the axis only.
- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- Stop: 1.73 mm behind the surface before it, as printed. The next distance is that much shorter
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
