# Zoom lens for an instant camera, 78-120 mm, F/10

- lens: US5485313A/table-1
- source: US5485313A
- example: Table 1, in text.md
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
| 1 | 77.9795 | 10 | 30 | 42.151 | 0.3 | 118.944 |
| 2 | 104.973 | 10 | 23 | 23.239 | 5.576 | 118.945 |
| 3 | 119.973 | 10 | 20 | 16.417 | 8.497 | 118.949 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3304.1212 | 2.5 | FK5 | asphere |
| 2 | 27.964 | d2 | air |  |
| 3 | 29.4444 | 19.82802 | ACRYLIC | asphere |
| 4 | -29.4988 | d4 | air | asphere |
| 5 | 69.3003 | 1.24499 | SF14 |  |
| 6 | 27.5475 | bf | air |  |

Index at 546.1 nm: FK5 1.48914, ACRYLIC 1.49354, SF14 1.76858.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.8963E-06 | -3.7344E-09 | 4.2323E-12 | 2.5231E-15 | -3.0762E-18 | -8.1682E-21 |
| 3 | -1 | -6.0912E-06 | -5.4378E-08 | 1.5967E-10 | 9.0665E-14 | -7.7705E-15 | 1.5054E-17 |
| 4 | 0 | 9.6052E-06 | -1.6273E-07 | 1.4385E-09 | -3.6565E-12 | -9.5067E-14 | 6.5097E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.9795 | mm | 0.155959 | printed | Table 1 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 118.944 | mm | 0.02 | printed | Table 1 |
| f_2 | focal length | position 2 | 104.973 | mm | 0.209946 | printed | Table 1 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 118.945 | mm | 0.13 | printed | Table 1 |
| f_3 | focal length | position 3 | 119.973 | mm | 0.239946 | printed | Table 1 |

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
