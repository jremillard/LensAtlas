# Zoom lens for an instant camera, 78-148 mm, F/8-14

- lens: US5485313A/table-6
- source: US5485313A
- example: Table 6, in text.md
- type: zoom lens
- elements: 5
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
- Stop: surface 10, see the notes.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | bf |
|---|---|---|---|---|---|---|
| 1 | 78.0157 | 8 | 31 | 35.376 | 0.016 | 115.113 |
| 2 | 112.037 | 10 | 21.5 | 15.339 | 7.402 | 115.131 |
| 3 | 148.092 | 14 | 15 | 4.443 | 14.944 | 115.168 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.1942 | 2.25 | FK5 | asphere |
| 2 | 30.5801 | d2 | air |  |
| 3 | 36.8083 | 17.79691 | ACRYLIC | asphere |
| 4 | -20.8846 | 4.7805 | air | asphere |
| 5 | -19.0006 | 2.69758 | SF1 |  |
| 6 | -50.7864 | 0.09 | air |  |
| 7 | -122.7282 | 4.38399 | ACRYLIC | asphere |
| 8 | -18.6433 | d6 | air | asphere |
| 9 | 99.5783 | 1.12049 | LAK21 |  |
| 10 | 24.7527 | bf | air |  |

Index at 546.1 nm: FK5 1.48914, ACRYLIC 1.49354, SF1 1.72311, LAK21 1.64304.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.3493E-06 | -1.9966E-08 | 4.8102E-11 | 5.6056E-15 | -2.5309E-16 | 3.0932E-19 |
| 3 | 0 | -1.7524E-05 | -2.7058E-08 | -1.5959E-10 | 1.5065E-13 | -5.6647E-16 | -1.1933E-17 |
| 4 | -1 | -2.0584E-06 | -2.089E-08 | -4.4171E-11 | -2.0239E-13 | -6.8139E-16 | 4.378E-18 |
| 7 | 0 | -1.9145E-05 | -1.0011E-07 | 2.8882E-10 | -2.4453E-12 | -4.9412E-14 | -3.9265E-16 |
| 8 | 0 | -1.5868E-05 | -2.314E-08 | -4.7459E-10 | 1.8169E-12 | -8.6775E-15 | -4.4529E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 78.0157 | mm | 0.1560314 | printed | Table 6 |
| f_2 | focal length | position 2 | 112.037 | mm | 0.224074 | printed | Table 6 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 115.131 | mm | 0.13 | printed | Table 6 |
| f_3 | focal length | position 3 | 148.092 | mm | 0.296184 | printed | Table 6 |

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
