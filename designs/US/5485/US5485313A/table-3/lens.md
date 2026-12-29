# Zoom lens for an instant camera, 75-125 mm, F/10

- lens: US5485313A/table-3
- source: US5485313A
- example: Table 3, in text.md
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
| 1 | 75.0204 | 10 | 32 | 27.902 | 0.191 | 95.3778 |
| 2 | 95.2262 | 10 | 23 | 14.133 | 4.518 | 95.3769 |
| 3 | 125.036 | 10 | 19 | 1.93 | 10.912 | 95.3809 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -103.866 | 2.265 | 1.494 / 52.7 | asphere |
| 2 | 42.0302 | d2 | air |  |
| 3 | 23.1953 | 6 | ACRYLIC | asphere |
| 4 | 175.1887 | 7.42601 | air |  |
| 5 | -197.0454 | 6 | ACRYLIC |  |
| 6 | -24.8371 | d6 | air | asphere |
| 7 | 246.3657 | 1.12796 | 1.769 / 27.2 |  |
| 8 | 40.7847 | bf | air |  |

Index at 546.1 nm: ACRYLIC 1.49354. The others are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.9157E-06 | -6.0045E-09 | 4.9235E-12 | 3.0532E-15 | -3.1568E-18 | -1.0484E-20 |
| 3 | -1 | -4.9716E-06 | -3.5214E-08 | -1.1278E-10 | 4.2662E-13 | 2.285E-15 | -1.5653E-17 |
| 6 | 0 | 2.2366E-05 | -2.0536E-07 | 2.4019E-09 | -4.5486E-12 | -1.8443E-13 | 1.0407E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75.0204 | mm | 0.1500408 | printed | Table 3 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 95.3778 | mm | 0.2 | printed | Table 3 |
| f_2 | focal length | position 2 | 95.2262 | mm | 0.1904524 | printed | Table 3 |
| f_3 | focal length | position 3 | 125.036 | mm | 0.250072 | printed | Table 3 |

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
