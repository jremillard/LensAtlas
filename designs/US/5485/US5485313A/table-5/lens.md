# Zoom lens for an instant camera, 87-160 mm, F/8-14

- lens: US5485313A/table-5
- source: US5485313A
- example: Table 5, in text.md
- type: zoom lens
- elements: 4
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
- Stop: surface 8, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | bf |
|---|---|---|---|---|---|---|
| 1 | 86.9996 | 8 | 28.7 | 44.413 | 3.481 | 124.644 |
| 2 | 124.401 | 10 | 20 | 24.047 | 13.104 | 124.647 |
| 3 | 160.004 | 14 | 14.5 | 13.504 | 22.259 | 124.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.6143 | 2.5 | FK5 | asphere |
| 2 | 37.9708 | d2 | air |  |
| 3 | 26.8378 | 24.61778 | ACRYLIC | asphere |
| 4 | -22.8222 | 0.1 | air | asphere |
| 5 | -27.8741 | 2.99731 | SF6 |  |
| 6 | -44.0898 | d6 | air |  |
| 7 | 85.1771 | 1.24499 | LAF7 |  |
| 8 | 31.8936 | bf | air |  |

Index at 546.1 nm: FK5 1.48914, ACRYLIC 1.49354, SF6 1.81265, LAF7 1.75456.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.0043E-06 | -1.2203E-08 | 2.3691E-11 | -6.6761E-16 | -7.7958E-17 | 8.4597E-20 |
| 3 | 0 | -7.4588E-06 | -2.4378E-09 | -8.4643E-11 | 5.8913E-15 | 2.3318E-15 | -8.5728E-18 |
| 4 | -1 | 3.6131E-06 | -3.5276E-08 | 0 | -8.9469E-14 | -2.2129E-15 | 7.6557E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86.9996 | mm | 0.1739992 | printed | Table 5 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 124.644 | mm | 0.02 | printed | Table 5 |
| f_2 | focal length | position 2 | 124.401 | mm | 0.248802 | printed | Table 5 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 124.647 | mm | 0.13 | printed | Table 5 |
| f_3 | focal length | position 3 | 160.004 | mm | 0.320008 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: the patent prints one term as 6-8102E-11. It is read as 6.8102E-11.
- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- Stop: the patent prints no distance for it. The text says that it is fixed at the image end of the
  lens, behind or in the last group. The last surface is used here.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
