# Zoom lens, 10 elements, 16.27 to 20.06 mm, f/4 to 4.3

- lens: US8223437B2/embodiment-4
- source: US8223437B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.27 to 20.06
- f_number: 4 to 4.3
- half_field_deg: 41.2 to 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Wide-angle zoom lens system". It
has 10 elements and one aspheric surface. The focal length is 16.27 to 20.06 mm at f/4 to 4.3, with
a half field of 41.2 to 35.4 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 16.27 | 4 | 41.2 | 12.731 | 8.639 | 37.313996 |
| 2 | 17.99 | 4.1 | 38.4 | 8.112 | 9.725 | 39.36922 |
| 3 | 20.06 | 4.3 | 35.4 | 3.471 | 10.834 | 41.926086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.758 | 1.347 | 1.6968 / 55.5 | element 1 |
| 2 | 14.485 | 5.773 | air |  |
| 3 | 28.719 | 1.381 | 1.8042 / 46.5 | element 2 |
| 4 | 16.255 | 0.224 | 1.52972 / 42.7 | element 3 |
| 5 | 11.7 | 11.526 | air | asphere |
| 6 | 38.471 | 2.94 | 1.80518 / 25.5 | element 4 |
| 7 | 128.668 | d7 | air |  |
| 8 | 46.545 | 2.926 | 1.70154 / 41.2 | element 5 |
| 9 | -181.784 | d9 | air |  |
| 10 | infinity | 1.36 | air | stop |
| 11 | 25.119 | 3.202 | 1.497 / 81.6 | element 6 |
| 12 | -16.746 | 1.2 | 1.8042 / 46.5 | element 7 |
| 13 | -648.376 | 3.5 | air |  |
| 14 | -127.802 | 1.5 | 1.8061 / 33.3 | element 8 |
| 15 | 27.885 | 0.489 | air |  |
| 16 | 49.883 | 3.442 | 1.48749 / 70.4 | element 9 |
| 17 | -18.144 | 0 | air |  |
| 18 | 876.856 | 2.042 | 1.48749 / 70.4 | element 10 |
| 19 | -29.727 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -1.572E-05 | -8.866E-08 | -7.099E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.27 | mm | 0.0651 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.31 | mm | 0.149 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 17.99 | mm | 0.072 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.37 | mm | 0.157 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 20.06 | mm | 0.0802 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.93 | mm | 0.168 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
