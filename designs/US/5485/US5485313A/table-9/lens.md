# Zoom lens for an instant camera, 84-217 mm, F/10

- lens: US5485313A/table-9
- source: US5485313A
- example: Table 9, in text.md
- type: zoom lens
- elements: 8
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
- Stop: surface 15, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | bf |
|---|---|---|---|---|---|---|
| 1 | 83.952 | 10 | 29.3 | 53.567 | 1.821 | 149.913 |
| 2 | 119.924 | 10 | 20 | 28.675 | 5.277 | 149.904 |
| 3 | 179.928 | 10 | 13 | 7.83 | 11.616 | 149.941 |
| 4 | 217.038 | 10 | 11 | 0.166 | 16.011 | 150.033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5401 | 2 | LAK9 |  |
| 2 | 23.355 | 8.45088 | air |  |
| 3 | 367.7721 | 2 | SK5 |  |
| 4 | 139.7349 | 0.0133 | air |  |
| 5 | 104.7151 | 4.33358 | 1.812 / 26.7 |  |
| 6 | 3313.9972 | 1.61359 | air |  |
| 7 | -88.4707 | 1 | ACRYLIC |  |
| 8 | 87.0517 | d2 | air | asphere |
| 9 | 23.8377 | 9 | FK5 |  |
| 10 | -27.7117 | 1 | 1.818 / 24.6 |  |
| 11 | -45.3598 | 0 | air |  |
| 12 | 57.3203 | 3 | ACRYLIC | asphere |
| 13 | -179.9489 | d6 | air |  |
| 14 | -109.1347 | 1.20072 | 1.466 / 78.5 |  |
| 15 | 20.1359 | bf | air |  |

Index at 546.1 nm: LAK9 1.69401, SK5 1.59142, ACRYLIC 1.49354, FK5 1.48914. The others are index /
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -4.396E-06 | 8.558E-09 | -5.7343E-11 | 3.9639E-14 | 3.7415E-16 | -6.1515E-19 |
| 12 | -1 | -1.2049E-05 | -2.2237E-08 | 1.5713E-10 | -6.1636E-13 | -8.1341E-15 | 4.1693E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83.952 | mm | 0.167904 | printed | Table 9 |
| f_2 | focal length | position 2 | 119.924 | mm | 0.239848 | printed | Table 9 |
| f_3 | focal length | position 3 | 179.928 | mm | 0.359856 | printed | Table 9 |
| f_4 | focal length | position 4 | 217.038 | mm | 0.434076 | printed | Table 9 |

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
