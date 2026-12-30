# Zoom lens, 11 elements, 2.85 to 9.81 mm, f/1.3 to 2.6

- lens: US9880375B2/table-5
- source: US9880375B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.85 to 9.81
- f_number: 1.3 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 2.85 to 9.81 mm
at f/1.3 to 2.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d7 | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 2.85 | 1.3 | 19.09 | 7.25 | 0.5 |
| 2 | 7.22 | 2.1 | 1.85 | 2.88 | 6.3 |
| 3 | 9.81 | 2.6 | 0.5 | 0.5 | 9.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.488 | 0.85 | 1.83481 / 42.73 | element 1 |
| 2 | 8.950 | 4.4 | air |  |
| 3 | -120.129 | 0.8 | 1.43875 / 94.95 | element 2 |
| 4 | 7.342 | 4 | air |  |
| 5 | -15.684 | 0.8 | 1.43875 / 94.95 | element 3 |
| 6 | 9.559 | 3.3 | 1.61340 / 44.27 | element 4 |
| 7 | -55.550 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.473 | 3.7 | 1.59522 / 67.74 | element 5, asphere |
| 10 | -15.594 | 0.15 | air | asphere |
| 11 | -28.453 | 0.8 | 1.64000 / 60.08 | element 6 |
| 12 | 13.162 | 4 | 1.59522 / 67.74 | element 7 |
| 13 | -13.219 | 0.3 | air |  |
| 14 | -36.745 | 0.8 | 1.83400 / 37.16 | element 8 |
| 15 | 9.420 | 0.32 | air |  |
| 16 | 9.691 | 3 | 1.59522 / 67.74 | element 9 |
| 17 | -16.403 | 0.16 | air |  |
| 18 | 37.265 | 3.3 | 1.59522 / 67.74 | element 10 |
| 19 | -7.959 | 0.8 | 1.61340 / 44.27 | element 11 |
| 20 | 35.632 | d20 | air | asphere |
| 21 | infinity | 2.78 | 1.51633 / 64.14 | prism, filter or cover glass |
| 22 | infinity | 3.4 | air |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.35805E-04 | 4.98236E-07 | -1.54009E-08 |
| 10 | 0 | 2.88682E-04 | 0 | 0 |
| 20 | 0 | 1.47907E-04 | 3.95693E-07 | 2.48465E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.85 | mm | 0.0114 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.039 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.22 | mm | 0.0289 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.81 | mm | 0.0392 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0565 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table puts the glass 1.51633 / 64.14 in the row of the 3.40 mm space. The other examples of
  the patent have the glass in the row of 2.78 mm, and so it is set here. Then the image lies at the
  printed 0.50 mm; as printed it lies 0.2 mm behind it.
