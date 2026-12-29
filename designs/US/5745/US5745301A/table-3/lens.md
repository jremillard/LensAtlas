# Small zoom lens for an electronic camera, 3.81-7 mm, F/2.6-2.8

- lens: US5745301A/table-3
- source: US5745301A
- example: Table 3, in text.md
- type: zoom lens
- elements: 4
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | v1 | v2 | bf |
|---|---|---|---|---|---|---|
| 1 | 3.80511 | 2.6 | 36 | 6.595 | 0 | 3.42291 |
| 2 | 4.89981 | 2.8 | 27 | 4.885 | 1.093 | 4.00483 |
| 3 | 6.50269 | 2.8 | 23 | 3.163 | 1.69 | 5.12847 |
| 4 | 6.99986 | 2.8 | 19 | 2.763 | 1.63 | 5.58981 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.9962 | 2.50844 | SK5 | asphere |
| 2 | 3.1866 | v1 | air |  |
| 3 | 2.8898 | 3.21633 | FK5 |  |
| 4 | 7.1808 | v2 | air | asphere |
| 5 | 3.2207 | 1.14834 | SK5 | asphere |
| 6 | -3.7108 | 1.44272 | STYRENE |  |
| 7 | 6.505 | bf | air | asphere |

Index at 546.1 nm: SK5 1.59142, FK5 1.48914, STYRENE 1.59495.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.7828E-05 | 1.1677E-05 | -8.8761E-08 | -1.3523E-08 | 4.3159E-10 | 0 |
| 4 | -1 | 1.0506E-02 | -8.6755E-04 | 1.3016E-03 | 3.3806E-04 | -3.8492E-04 | 8.8656E-05 |
| 5 | 0 | 3.1087E-04 | -3.4019E-04 | 5.3088E-04 | 2.4463E-05 | -1.3487E-04 | 3.6458E-05 |
| 7 | 0 | 1.0152E-02 | 4.4352E-04 | 3.207E-04 | 1.6785E-04 | 2.4794E-05 | -1.1762E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.80511 | mm | 0.01 | printed | Table 3 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 3.42291 | mm | 0.13 | printed | Table 3 |
| f_2 | focal length | position 2 | 4.89981 | mm | 0.01 | printed | Table 3 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 4.00483 | mm | 0.1 | printed | Table 3 |
| f_3 | focal length | position 3 | 6.50269 | mm | 0.01300538 | printed | Table 3 |
| bf_3 | paraxial image from the last surface of the table | position 3 | 5.12847 | mm | 0.04 | printed | Table 3 |
| f_4 | focal length | position 4 | 6.99986 | mm | 0.01399972 | printed | Table 3 |
| bf_4 | paraxial image from the last surface of the table | position 4 | 5.58981 | mm | 0.09 | printed | Table 3 |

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
