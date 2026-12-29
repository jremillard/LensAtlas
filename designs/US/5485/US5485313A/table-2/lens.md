# Zoom lens for an instant camera, 78-120 mm, F/10

- lens: US5485313A/table-2
- source: US5485313A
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
- Stop: surface 6, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | bf |
|---|---|---|---|---|---|---|
| 1 | 77.9616 | 10 | 30 | 42.077 | 3.535 | 117.108 |
| 2 | 104.936 | 10 | 23 | 27.491 | 7.33 | 127.98 |
| 3 | 119.925 | 10 | 20 | 21.588 | 9.956 | 131.154 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 879.6939 | 2.5 | FK5 | asphere |
| 2 | 26.2774 | d2 | air |  |
| 3 | 33.6184 | 18.53512 | ACRYLIC | asphere |
| 4 | -31.4526 | d4 | air | asphere |
| 5 | 51.6391 | 1.24499 | SF14 |  |
| 6 | 26.2562 | bf | air |  |

Index at 546.1 nm: FK5 1.48914, ACRYLIC 1.49354, SF14 1.76858.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.2383E-06 | -5.9305E-09 | 5.5323E-12 | 7.34E-15 | 7.2597E-19 | -2.7735E-20 |
| 3 | -1 | -7.2431E-06 | -4.4641E-08 | 2.0719E-10 | -3.8373E-13 | -1.0862E-14 | 4.6448E-17 |
| 4 | 0 | 5.4039E-06 | -1.5831E-07 | 1.6836E-09 | -3.2557E-12 | -9.9817E-14 | 5.6546E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.9616 | mm | 0.1559232 | printed | Table 2 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 117.108 | mm | 0.02 | printed | Table 2 |
| f_2 | focal length | position 2 | 104.936 | mm | 0.209872 | printed | Table 2 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 127.98 | mm | 0.02 | printed | Table 2 |
| f_3 | focal length | position 3 | 119.925 | mm | 0.23985 | printed | Table 2 |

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
