# Small zoom lens for an electronic camera, 4-9 mm, F/2.6-2.8

- lens: US5745301A/table-6
- source: US5745301A
- example: Table 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 4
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | v1 | v2 | v3 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 3.99978 | 2.6 | 29 | 0.274 | 7.981 | 0.038 | 3.68488 |
| 2 | 5.50059 | 2.8 | 23 | 1.305 | 5.58 | 0.759 | 4.33332 |
| 3 | 8.00048 | 2.8 | 15 | 2.386 | 3.179 | 0.896 | 5.51748 |
| 4 | 9.00135 | 2.8 | 13 | 3.297 | 2.727 | 0.104 | 5.84972 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7245 | 3 | ACRYLIC |  |
| 2 | 404.186 | v1 | air | asphere |
| 3 | -45.1943 | 2.57119 | SK5 | asphere |
| 4 | 3.5966 | v2 | air |  |
| 5 | 3.188 | 3.27368 | FK5 |  |
| 6 | 6.8115 | v3 | air | asphere |
| 7 | 3.4793 | 1.14834 | SK5 | asphere |
| 8 | -4.0125 | 1.52903 | STYRENE |  |
| 9 | 10.9772 | bf | air | asphere |

Index at 546.1 nm: ACRYLIC 1.49354, SK5 1.59142, FK5 1.48914, STYRENE 1.59495.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.1059E-05 | 2.9993E-06 | -1.6302E-08 | -1.0399E-09 | -1.7818E-11 | 4.5793E-13 |
| 3 | 0 | 2.4601E-04 | 9.2334E-06 | -8.463E-08 | -1.2976E-08 | -2.9683E-10 | 2.3802E-11 |
| 6 | -1 | 8.3243E-03 | -2.0301E-03 | 1.1581E-03 | 3.7123E-04 | -3.7992E-04 | 8.1376E-05 |
| 7 | 0 | 5.0383E-04 | 1.3227E-04 | -2.5209E-05 | -1.8024E-05 | 2.1934E-06 | 5.0602E-06 |
| 9 | 0 | 7.7885E-03 | 4.4442E-04 | 1.1285E-04 | 2.6862E-05 | -3.7025E-06 | -1.756E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99978 | mm | 0.01 | printed | Table 6 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 3.68488 | mm | 0.12 | printed | Table 6 |
| f_2 | focal length | position 2 | 5.50059 | mm | 0.01100118 | printed | Table 6 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 4.33332 | mm | 0.1 | printed | Table 6 |
| f_3 | focal length | position 3 | 8.00048 | mm | 0.01600096 | printed | Table 6 |
| bf_3 | paraxial image from the last surface of the table | position 3 | 5.51748 | mm | 0.04 | printed | Table 6 |
| f_4 | focal length | position 4 | 9.00135 | mm | 0.0180027 | printed | Table 6 |
| bf_4 | paraxial image from the last surface of the table | position 4 | 5.84972 | mm | 0.09 | printed | Table 6 |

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
