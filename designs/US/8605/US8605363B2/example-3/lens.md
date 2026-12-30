# Camera lens with inner focusing, 30 mm, f/3.54

- lens: US8605363B2/example-3
- source: US8605363B2
- example: Example 3, in text.md
- type: camera lens, prime
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 30 to 19
- f_number: 3.54 to 4.1
- half_field_deg: 25.3 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony. To focus, only one small lens group in the middle moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | infinity | 30 | 3.54 | 25.3 | 1.03 | 13.03 |
| 2 | 22.657 | 19 | 4.1 | not given | 6.56 | 7.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.611 | 0.8 | 1.51680 / 64.20 | element 1 |
| 2 | 7.876 | 0.2 | 1.53610 / 41.2 | element 2 |
| 3 | 7.203 | 2.94 | air | asphere |
| 4 | 22.605 | 1.87 | 1.84666 / 23.78 | element 3 |
| 5 | -250 | 4.45 | air |  |
| 6 | infinity | 4.36 | air | stop |
| 7 | -570959.758 | 1 | 1.84666 / 23.78 | element 4 |
| 8 | 15.967 | 4.99 | 1.51680 / 64.20 | element 5 |
| 9 | -37.596 | 0.5 | air |  |
| 10 | 22.552 | 4.03 | 1.61881 / 63.86 | element 6, asphere |
| 11 | -12.996 | d11 | air | asphere |
| 12 | 132.018 | 0.8 | 1.77250 / 49.62 | element 7 |
| 13 | 12.784 | d13 | air | asphere |
| 14 | 25.076 | 3 | 1.84666 / 23.78 | element 8 |
| 15 | 38.589 | 23.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.0506 | -1.5403E-04 | -4.7926E-06 | 5.248E-08 | -2.7248E-09 |
| 10 | -0.3705 | -4.6113E-05 | -1.6401E-07 | 5.6221E-09 | -1.2939E-10 |
| 11 | 0.8893 | 1.2728E-04 | 4.5991E-07 | 3.7545E-09 | -3.0634E-12 |
| 13 | -0.8959 | 3.9849E-05 | -1.7211E-07 | 4.1223E-09 | -5.2291E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | the table of Example 3 |
| f_2 | focal length | position 2 | 19 | mm | 0.11 | printed | the table of Example 3 |
| bf_1 | paraxial image distance from the last surface | position 1 | 23.7 | mm | 0.46 | printed | the table of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place.
- For a distant object the image lies 0.35 mm in front of the printed place, and light near the edge
  of the picture is not sharp at full opening. No single number of the table explains it. At the
  closest distance the lens is sharp. The table is kept as printed.
- The focal lengths of the table are up to 0.44 % off the printed ones: the numbers of the table are
  rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
