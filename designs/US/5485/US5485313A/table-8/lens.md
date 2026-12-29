# Zoom lens for an instant camera, 87-224 mm, F/10

- lens: US5485313A/table-8
- source: US5485313A
- example: Table 8, in text.md
- type: zoom lens
- elements: 7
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
- Stop: surface 13, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | bf |
|---|---|---|---|---|---|---|
| 1 | 86.9646 | 10 | 28.7 | 60.188 | 2.738 | 152.442 |
| 2 | 124.22 | 10 | 20 | 32.791 | 5.967 | 152.241 |
| 3 | 185.864 | 10 | 13 | 9.477 | 11.998 | 151.822 |
| 4 | 223.549 | 10 | 11 | 0.172 | 16.723 | 151.545 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.1313 | 2.07373 | LAK9 |  |
| 2 | 30.0012 | 7.26503 | air |  |
| 3 | -111.9979 | 1.03687 | ACRYLIC |  |
| 4 | 143.973 | 0 | air | asphere |
| 5 | 111.3747 | 4 | SF6 |  |
| 6 | 275.4295 | d6 | air |  |
| 7 | 43.2028 | 3.1106 | ACRYLIC | asphere |
| 8 | -2163.1731 | 0 | air |  |
| 9 | 31.1591 | 9.33179 | FK5 |  |
| 10 | -26.5027 | 1.03687 | SF57 |  |
| 11 | -37.4162 | d11 | air |  |
| 12 | -147.427 | 1.24499 | FK5 |  |
| 13 | 19.8176 | bf | air |  |

Index at 546.1 nm: LAK9 1.69401, ACRYLIC 1.49354, SF6 1.81265, FK5 1.48914, SF57 1.85504.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -8.7926E-07 | 2.4773E-09 | -8.3346E-12 | -4.9026E-15 | 4.8379E-17 | -4.0489E-20 |
| 7 | 0 | -6.4937E-06 | 3.1109E-09 | -7.4365E-11 | 8.8832E-14 | 1.5862E-15 | -5.3996E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86.9646 | mm | 0.1739292 | printed | Table 8 |
| f_2 | focal length | position 2 | 124.22 | mm | 0.24844 | printed | Table 8 |
| f_3 | focal length | position 3 | 185.864 | mm | 0.371728 | printed | Table 8 |
| f_4 | focal length | position 4 | 223.549 | mm | 0.447098 | printed | Table 8 |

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
