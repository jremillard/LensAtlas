# Zoom lens, 8 elements, 4.33 to 13.1 mm, f/2.86 to 4.87

- lens: US6618210B2/embodiment-10
- source: US6618210B2
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.33 to 13.1
- f_number: 2.86 to 4.87
- half_field_deg: 30 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 8 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d6 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.33 | infinity | 2.86 | 30 | 13.81397 | 2.20675 | 1.59012 | 1.6529 |
| 2 | 8.67 | infinity | 3.8 | 16.1 | 4.20997 | 4.44595 | 4.5296 | 1.5224 |
| 3 | 13.1 | infinity | 4.87 | 10.8 | 1.28197 | 9.13211 | 6.08009 | 1.45 |
| 4 | not given | 100 | not given | not given | 13.81397 | 1.70301 | 2.09386 | 1.6529 |
| 5 | not given | 100 | not given | not given | 4.20997 | 3.03065 | 5.94491 | 1.5223 |
| 6 | not given | 100 | not given | not given | 1.28197 | 6.40508 | 8.80712 | 1.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.5719 | 2 | 1.52540 / 56.25 | element 1 |
| 2 | 39.2868 | 1.3 | air | asphere |
| 3 | -20.0546 | 1 | 1.63854 / 55.38 | element 2 |
| 4 | 5.2 | 3.5745 | air |  |
| 5 | 9.3216 | 1.4617 | 1.80518 / 25.42 | element 3 |
| 6 | 14.0641 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 4.4179 | 0.8 | 1.52540 / 56.25 | element 4, asphere |
| 9 | 4.0737 | 0.6355 | air |  |
| 10 | 5.5 | 2 | 1.77250 / 49.60 | element 5 |
| 11 | -12.8 | 0.8 | 1.80809 / 22.76 | element 6 |
| 12 | 23.4461 | 1.4502 | air |  |
| 13 | 6.0905 | 1 | 1.52540 / 56.25 | element 7, asphere |
| 14 | 5.0127 | d14 | air |  |
| 15 | -94.6826 | 1.4 | 1.51633 / 64.14 | element 8 |
| 16 | -14.1789 | d16 | air |  |
| 17 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover plate |
| 18 | infinity | 1.36 | 1.54771 / 62.84 | filter or cover plate |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.2517E-04 | 2.2895E-06 | 4.3661E-08 |
| 8 | 0 | -5.335E-05 | 4.1213E-07 | -8.8818E-07 |
| 13 | 0 | -2.2384E-03 | -6.437E-05 | -3.7447E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.013 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 8.67 | mm | 0.026 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 13.1 | mm | 0.039 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A8 of surface 13 without its minus sign.
- The patent prints the Abbe number 94.14 for the last cover plate. It is 64.14, as for the same
  glass on the line above and in all other embodiments.
- The printed table does not lead to the printed image distance of 1.2 mm: the image lies 1.653,
  1.522 and 1.450 mm behind the last plate at the three positions, for a far object and for an
  object at 100 mm alike. All printed focal lengths, those of the groups too, come out, and the
  picture is sharp there, so the lens itself is right. One of the spaces behind the third group must
  be misprinted. The last thickness is calculated.
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field.
- The table was read by an AI from the text of the patent and traced before it was taken.
