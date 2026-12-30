# Zoom lens, 9 elements, 6.31 to 44.97 mm, f/2.69 to 6.08

- lens: US7859766B2/table-3
- source: US7859766B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.31 to 44.97
- f_number: 2.69 to 6.08
- half_field_deg: 31.57 to 4.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 2 aspheric surfaces. The focal length is 6.31 to 44.97 mm
at f/2.69 to 6.08, with a half field of 31.57 to 4.92 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.31 | 2.69 | 31.57 | 0.3 | 15.31 | 5.05 | 5.68 |
| 2 | 11.73 | 3.21 | 18.27 | 5.28 | 8.59 | 7.5 | 6.77 |
| 3 | 16.86 | 3.61 | 12.95 | 8.03 | 5.84 | 10 | 7.11 |
| 4 | 34.12 | 4.86 | 6.48 | 12.03 | 1.93 | 19.63 | 5.74 |
| 5 | 44.97 | 6.08 | 4.92 | 12.08 | 0.85 | 27.59 | 4.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.017 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 14.047 | 3.5 | 1.77250 / 49.6 | element 2 |
| 3 | 96.418 | d3 | air |  |
| 4 | 28.407 | 0.7 | 1.88300 / 40.8 | element 3 |
| 5 | 6.122 | 3.2 | air |  |
| 6 | -62.491 | 0.6 | 1.77250 / 49.6 | element 4 |
| 7 | 14.195 | 0.4 | air |  |
| 8 | 10.646 | 1.7 | 1.92286 / 18.9 | element 5 |
| 9 | 30.111 | d9 | air |  |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.045 | 2.25 | 1.80447 / 40.9 | element 6, asphere |
| 12 | 38.529 | 0.2 | air | asphere |
| 13 | 21.194 | 0.5 | 1.80809 / 22.8 | element 7 |
| 14 | 4.183 | 0.6 | air |  |
| 15 | 11.043 | 1.3 | 1.69680 / 55.5 | element 8 |
| 16 | -67.906 | 0.18 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | 13.870 | 1.6 | 1.60311 / 60.6 | element 9 |
| 19 | 81.251 | d19 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.1 | prism, filter or cover glass |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.00072962 | -3.58262E-04 | -2.877E-06 | -5.14369E-07 |
| 12 | -21.3283 | 1.28553E-04 | 1.02419E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.31 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.73 | mm | 0.0469 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.27 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 16.86 | mm | 0.0674 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.00843 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.95 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 34.12 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.5 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 6.48 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 44.97 | mm | 0.18 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.5 | mm | 0.0225 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.92 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
