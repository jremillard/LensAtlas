# Small zoom lens for an electronic camera, 2.75-5.5 mm, F/1.7-2.5

- lens: US5745301A/table-2
- source: US5745301A
- example: Table 2, in text.md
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
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | v1 | v2 | bf |
|---|---|---|---|---|---|---|
| 1 | 2.75018 | 1.7 | 36 | 4.398 | 0.468 | 0.805822 |
| 2 | 4.00022 | 2.1 | 26.5 | 2.249 | 2.797 | 0.625972 |
| 3 | 5.49945 | 2.5 | 18 | 0.644 | 3.998 | 1.02967 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.3243 | 4.3883 | ACRYLIC | asphere |
| 2 | 2.511 | v1 | air | asphere |
| 3 | 5.3905 | 4.12155 | FC5 | asphere |
| 4 | -3.9133 | v2 | air |  |
| 5 | 3.0405 | 3.81871 | FC5 | asphere |
| 6 | 3.4578 | bf | air | asphere |

Index at 546.1 nm: ACRYLIC 1.49354, FC5 1.48914.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4639E-03 | 2.6163E-05 | -4.8682E-07 | -5.8626E-09 | 7.8908E-11 | 8.5932E-14 |
| 2 | 0 | 8.535E-03 | 1.5387E-03 | 9.7529E-05 | -8.0871E-06 | -1.8211E-06 | 7.8755E-07 |
| 3 | 0 | 1.9156E-03 | -1.1891E-03 | -8.9141E-04 | 5.0152E-04 | -1.1451E-04 | 9.008E-06 |
| 5 | 0 | -5.6232E-03 | -2.076E-03 | 2.4941E-04 | 9.7952E-05 | 5.5174E-06 | -7.5037E-06 |
| 6 | 0 | -6.2186E-02 | 2.4896E-04 | 6.7076E-03 | -5.2346E-04 | -4.7997E-04 | 7.1999E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.75018 | mm | 0.01 | printed | Table 2 |
| f_2 | focal length | position 2 | 4.00022 | mm | 0.01 | printed | Table 2 |
| f_3 | focal length | position 3 | 5.49945 | mm | 0.0109989 | printed | Table 2 |
| bf_3 | paraxial image from the last surface of the table | position 3 | 1.02967 | mm | 0.17 | printed | Table 2 |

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
