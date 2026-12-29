# Small zoom lens for an electronic camera, 2.75-5.5 mm, F/1.7-2.5

- lens: US5745301A/table-7
- source: US5745301A
- example: Table 7, in text.md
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
| 1 | 2.75008 | 1.7 | 38 | 5.053 | 0.323 | 1.40448 |
| 2 | 5.50013 | 2.5 | 18 | 0.45 | 4.926 | 1.40448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2798 | 3.81301 | ACRYLIC | asphere |
| 2 | 2.3184 | v1 | air | asphere |
| 3 | -8.6346 | 1.14 | FK5 | asphere |
| 4 | infinity | 1.14707 | FK5 | stop, inside the lens |
| 5 | -2.5287 | v2 | air | asphere |
| 6 | 4.4628 | 1.42354 | SF2 | asphere |
| 7 | 2.3232 | 3.769 | FK5 |  |
| 8 | -2.4592 | bf | air | asphere |

Index at 546.1 nm: ACRYLIC 1.49354, FK5 1.48914, SF2 1.65222.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2527E-03 | -7.9555E-07 | 1.4713E-06 | 5.5037E-08 | 1.5157E-09 | -9.3093E-12 |
| 2 | 0 | -1.2812E-02 | -8.166E-05 | -2.8414E-04 | -1.1018E-05 | 1.6584E-05 | 6.292E-06 |
| 3 | 0 | -6.9214E-03 | -1.1828E-02 | -2.6848E-03 | 1.32E-03 | 8.4427E-04 | -2.8703E-04 |
| 5 | 0 | 5.8279E-03 | -5.1619E-03 | -5.5055E-04 | 7.3209E-04 | 2.3819E-04 | -1.1639E-04 |
| 6 | 0 | -2.1316E-03 | 6.1825E-04 | 9.9131E-07 | -4.882E-06 | -1.5303E-06 | 2.2678E-07 |
| 8 | 0 | 2.9516E-02 | -1.6791E-03 | -1.9826E-04 | 3.9826E-05 | 2.034E-05 | -2.2356E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.75008 | mm | 0.01 | printed | Table 7 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 1.40448 | mm | 0.02 | printed | Table 7 |
| f_2 | focal length | position 2 | 5.50013 | mm | 0.01100026 | printed | Table 7 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 1.40448 | mm | 0.02 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table says "- k" for the column of the conic constants. The number is used as the usual K, and
  the printed focal lengths and image distances follow from it on the axis only.
- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- Stop: the patent places it inside the lens, 1.14 mm behind its front.
- The table was read by an AI from the text of the patent and traced before it was taken.
