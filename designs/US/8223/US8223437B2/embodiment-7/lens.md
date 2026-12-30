# Zoom lens, 10 elements, 16.27 to 20.02 mm, f/4 to 4.3

- lens: US8223437B2/embodiment-7
- source: US8223437B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.27 to 20.02
- f_number: 4 to 4.3
- half_field_deg: 41.3 to 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Wide-angle zoom lens system". It
has 10 elements and one aspheric surface. The focal length is 16.27 to 20.02 mm at f/4 to 4.3, with
a half field of 41.3 to 35.5 degrees. The table gives 3 positions.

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
| 1 | 16.27 | 4 | 41.3 | 13.385 | 8.476 | 37.169682 |
| 2 | 17.99 | 4.1 | 38.5 | 8.992 | 9.648 | 39.245852 |
| 3 | 20.02 | 4.3 | 35.5 | 4.637 | 10.649 | 41.813781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.091 | 1.347 | 1.713 / 53.9 | element 1 |
| 2 | 16.625 | 5.511 | air |  |
| 3 | 28.774 | 1.391 | 1.8042 / 46.5 | element 2 |
| 4 | 15.673 | 0.224 | 1.52972 / 42.7 | element 3 |
| 5 | 11.7 | 15.045 | air | asphere |
| 6 | 42.487 | 1.942 | 1.80518 / 25.5 | element 4 |
| 7 | 84.974 | d7 | air |  |
| 8 | 36.911 | 3.187 | 1.6727 / 32.2 | element 5 |
| 9 | -222.501 | d9 | air |  |
| 10 | infinity | 1.36 | air | stop |
| 11 | 33.153 | 3.062 | 1.497 / 81.6 | element 6 |
| 12 | -17.822 | 1.2 | 1.8061 / 40.7 | element 7 |
| 13 | -434.082 | 4 | air |  |
| 14 | -474.184 | 1.501 | 1.7552 / 27.5 | element 8 |
| 15 | 30.429 | 0.55 | air |  |
| 16 | 80.069 | 2.926 | 1.48749 / 70.4 | element 9 |
| 17 | -22.48 | 0 | air |  |
| 18 | 147.854 | 2.043 | 1.48749 / 70.4 | element 10 |
| 19 | -32 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 2.683E-06 | -3.696E-08 | -4.415E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.27 | mm | 0.0651 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.17 | mm | 0.149 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 17.99 | mm | 0.072 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.25 | mm | 0.157 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 20.02 | mm | 0.0801 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.82 | mm | 0.167 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
