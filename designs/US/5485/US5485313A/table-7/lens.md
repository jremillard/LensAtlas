# Zoom lens for an instant camera, 87-177 mm, F/8-14

- lens: US5485313A/table-7
- source: US5485313A
- example: Table 7, in text.md
- type: zoom lens
- elements: 6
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

A zoom lens for instant photography by Polaroid, from the patent "Zoom lens systems". Instant film
is large, so the picture is large too and the lens has a long distance to the film. It has three
groups: the first spreads the light, the second collects it, and the last spreads it again. Some
lenses are plastic with aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | bf |
|---|---|---|---|---|---|---|
| 1 | 87.0036 | 8 | 28.7 | 42.741 | 0.018 | 128.68 |
| 2 | 124.446 | 10 | 20 | 20.114 | 8.465 | 128.682 |
| 3 | 176.782 | 14 | 13 | 4.937 | 19.854 | 128.683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -109.0711 | 2.5 | BK7 | asphere |
| 2 | 38.6965 | d2 | air |  |
| 3 | 35.0238 | 6.64671 | ACRYLIC | asphere |
| 4 | -39.3508 | 3.97927 | air |  |
| 5 | -37.6384 | 6.65 | ACRYLIC |  |
| 6 | -20.1876 | 1.09379 | air | asphere |
| 7 | -21.918 | 2.99731 | 1.645 / 34.6 |  |
| 8 | -144.6422 | 2.5845 | air |  |
| 9 | -121.9281 | 4.8711 | ACRYLIC | asphere |
| 10 | -21.8807 | d4 | air | asphere |
| 11 | 104.9711 | 1.24499 | 1.748 / 40.2 |  |
| 12 | 31.4413 | bf | air |  |

Index at 546.1 nm: BK7 1.51872, ACRYLIC 1.49354. The others are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.0293E-06 | -6.6558E-09 | 1.0255E-11 | 1.9775E-15 | -3.4542E-17 | 3.2103E-20 |
| 3 | 0 | -1.0308E-05 | -1.3218E-08 | -7.635E-11 | 6.5145E-14 | 1.4877E-15 | -7.007E-18 |
| 6 | -1 | -2.3701E-06 | -7.6668E-09 | -8.1017E-12 | 1.8288E-15 | -1.0832E-16 | -2.4292E-18 |
| 9 | 0 | -1.6883E-05 | 2.2446E-09 | 1.0884E-11 | 4.2466E-13 | 4.4431E-15 | 1.2455E-17 |
| 10 | 0 | -1.1815E-05 | 1.3151E-08 | -6.4491E-11 | 2.7035E-13 | 3.0739E-15 | 1.7923E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87.0036 | mm | 0.1740072 | printed | Table 7 |
| f_2 | focal length | position 2 | 124.446 | mm | 0.248892 | printed | Table 7 |
| f_3 | focal length | position 3 | 176.782 | mm | 0.353564 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- Stop: the patent prints no distance for it. The text says that it is fixed at the image end of the
  lens, behind or in the last group. The last surface is used here.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
