# Zoom lens for an instant camera, 87-160 mm, F/10

- lens: US5485313A/table-4
- source: US5485313A
- example: Table 4, in text.md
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
| 1 | 87.0056 | 10 | 28.7 | 46.564 | 2.626 | 123.972 |
| 2 | 124.409 | 10 | 20 | 24.115 | 10.989 | 123.973 |
| 3 | 160.014 | 10 | 14.5 | 12.493 | 18.945 | 123.975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.678 | 2.5 | FK5 | asphere |
| 2 | 41.1559 | d2 | air |  |
| 3 | 26.5909 | 24.05444 | ACRYLIC | asphere |
| 4 | -22.8423 | 0.05 | air | asphere |
| 5 | -27.7884 | 2.99731 | SF6 |  |
| 6 | -42.6129 | d6 | air |  |
| 7 | 117.7337 | 1.24499 | LAF7 |  |
| 8 | 33.7431 | bf | air |  |

Index at 546.1 nm: FK5 1.48914, ACRYLIC 1.49354, SF6 1.81265, LAF7 1.75456.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.5697E-06 | -1.2045E-08 | 2.3217E-11 | -3.4428E-16 | -7.4003E-17 | 7.9976E-20 |
| 3 | 0 | -7.7342E-06 | -4.6162E-09 | -7.8872E-11 | 2.7589E-14 | 2.3366E-15 | -8.9471E-18 |
| 4 | -1 | 4.1044E-06 | -3.7268E-08 | 7.6259E-11 | -3.5244E-14 | -2.2513E-15 | 6.2032E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87.0056 | mm | 0.1740112 | printed | Table 4 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 123.972 | mm | 0.02 | printed | Table 4 |
| f_2 | focal length | position 2 | 124.409 | mm | 0.248818 | printed | Table 4 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 123.973 | mm | 0.12 | printed | Table 4 |
| f_3 | focal length | position 3 | 160.014 | mm | 0.320028 | printed | Table 4 |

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
