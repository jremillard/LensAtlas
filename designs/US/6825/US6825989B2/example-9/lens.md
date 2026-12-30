# Zoom lens, 19 elements, 7.2601 to 74.74571 mm, f/2.8 to 3.5

- lens: US6825989B2/example-9
- source: US6825989B2
- example: Example 9 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.2601 to 74.74571
- f_number: 2.8 to 3.5
- half_field_deg: 38.43 to 4.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 19 elements and 3 aspheric
surfaces. The focal length is 7.2601 to 74.74571 mm at f/2.8 to 3.5, with a half field of 38.43 to
4.12 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d20 | d28 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.2601 | 2.8 | 38.43 | 1.22382 | 44.41629 | 18.02944 | 1.56309 | 2 | 1.24 |
| 2 | 13.0001 | 3.2311 | not given | 10.57521 | 22.39761 | 9.25134 | 6.26309 | 5.88418 | 1.24 |
| 3 | 23.3 | 3.5 | 12.96 | 30.86112 | 12.10735 | 6.7523 | 10.18795 | 8.79568 | 1.24 |
| 4 | 41.72939 | 3.5 | not given | 47.17255 | 5.55 | 3.90933 | 14.94609 | 11.11914 | 1.24 |
| 5 | 74.74571 | 3.5 | 4.12 | 60.3306 | 2.52402 | 1.06282 | 18.74913 | 9.89434 | 1.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.4804 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 73.928 | 0.6131 | air |  |
| 3 | 82.0053 | 7.1121 | 1.497 / 81.54 | element 2 |
| 4 | -2731.9228 | 0.2 | air |  |
| 5 | 73.7403 | 6.0707 | 1.6968 / 55.53 | element 3 |
| 6 | 689.0297 | d6 | air |  |
| 7 | 327.5056 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 14.261 | 8.5253 | air |  |
| 9 | -89.412 | 1.3 | 1.7725 / 49.6 | element 5 |
| 10 | 38.2328 | 0.2 | 1.53508 / 40.94 | element 6 |
| 11 | 28.4986 | 2.523 | air | asphere |
| 12 | 47.5033 | 1.179 | 1.48749 / 70.23 | element 7 |
| 13 | 34.1694 | 3.2934 | 1.84666 / 23.78 | element 8 |
| 14 | -324.6493 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 16.9572 | 7.2692 | 1.497 / 81.54 | element 9, asphere |
| 17 | 452.64 | 0.1 | air |  |
| 18 | 136.4678 | 1.101 | 1.8061 / 40.92 | element 10 |
| 19 | 15.7221 | 5.6961 | 1.497 / 81.54 | element 11 |
| 20 | -38.5697 | d20 | air |  |
| 21 | 58.4853 | 3.0175 | 1.84666 / 23.78 | element 12 |
| 22 | -202.3168 | 1.4952 | 1.51633 / 64.14 | element 13 |
| 23 | 15.1757 | 8.9786 | air |  |
| 24 | -49.4262 | 5.1311 | 1.497 / 81.54 | element 14, asphere |
| 25 | -19.2986 | 0.15 | air |  |
| 26 | 18.4543 | 5.9364 | 1.618 / 63.33 | element 15 |
| 27 | -38.6487 | 1 | 1.84666 / 23.78 | element 16 |
| 28 | 76.9096 | d28 | air |  |
| 29 | infinity | 16 | 1.51633 / 64.14 | element 17 |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 2.6 | 1.54771 / 62.84 | element 18 |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 0.75 | 1.51633 / 64.14 | element 19 |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.908E-05 | -4.7003E-08 | 1.3039E-11 |
| 16 | 0 | -2.694E-05 | -2.6991E-08 | -4.185E-11 |
| 24 | 0 | 4.8837E-06 | 4.0251E-08 | 5.0375E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2601 | mm | 0.029 | printed | Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.24 | mm | 0.0435606 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 13.0001 | mm | 0.052 | printed | Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.24 | mm | 0.0780006 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.24 | mm | 0.1398 | printed | Example 9 in text.md |
| f_4 | focal length | position 4 | 41.72939 | mm | 0.167 | printed | Example 9 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 1.24 | mm | 0.25037634 | printed | Example 9 in text.md |
| f_5 | focal length | position 5 | 74.74571 | mm | 0.299 | printed | Example 9 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 1.24 | mm | 0.44847426 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 6 is labelled d_4 in the zooming data.
- The table was read by an AI from the text of the patent and traced before it was taken.
