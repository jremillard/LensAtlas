# Zoom lens, 18 elements, 14.56 to 211.202 mm, f/3.64 to 5.82

- lens: US9398201B2/embodiment-6
- source: US9398201B2
- example: Embodiment 6, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.56 to 211.202
- f_number: 3.64 to 5.82
- half_field_deg: 39.64 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 18 elements and 3 aspheric
surfaces. The focal length is 14.56 to 211.202 mm at f/3.64 to 5.82, with a half field of 39.64 to
2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.56 | 3.64006 | 39.6409 | 0.45 | 32.119 | 1.6 | 7.4237 | 0.45 | 20.80232 |
| 2 | 55.4539 | 4.99211 | 10.6801 | 30.568 | 8.1117 | 5.9123 | 7.5518 | 11.4913 | 20.803109 |
| 3 | 211.2016 | 5.8246 | 2.9009 | 59.4364 | 1 | 1.5856 | 13.6542 | 26.3664 | 20.805455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.106 | 1.8 | 1.72825 / 28.3 | element 1 |
| 2 | 61.7798 | 6.8461 | 1.437 / 95.1 | element 2 |
| 3 | -325.5328 | 0.2 | air |  |
| 4 | 61.4978 | 3.9367 | 1.59282 / 68.6 | element 3 |
| 5 | 196.3863 | d5 | air |  |
| 6 | 47.4915 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 14.7023 | 7.3256 | air |  |
| 8 | -32.8741 | 0.7 | 1.8042 / 46.5 | element 5 |
| 9 | 63.1899 | 0.2 | air |  |
| 10 | 33.0196 | 3.5546 | 1.94595 / 18 | element 6 |
| 11 | -58.9666 | 2.1273 | air |  |
| 12 | -22.3794 | 0.7 | 1.90366 / 31.3 | element 7 |
| 13 | -77.3002 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 17.1276 | 1.3213 | 1.92286 / 20.9 | element 8 |
| 16 | 23.2361 | 1.1105 | air |  |
| 17 | 135.0537 | 0.8 | 1.772 / 50 | element 9 |
| 18 | 69.7536 | 0.2 | air | asphere |
| 19 | 18.8029 | 3.7769 | 1.48749 / 70.4 | element 10 |
| 20 | -34.7711 | 0.2 | air |  |
| 21 | 55.5433 | 0.6 | 1.80518 / 25.5 | element 11 |
| 22 | 11.8161 | 2.263 | 1.48749 / 70.4 | element 12 |
| 23 | 22.1511 | 1.4539 | air |  |
| 24 | 30.1106 | 3.3144 | 1.525 / 70.3 | element 13, asphere |
| 25 | -23.7461 | 0.6 | 1.51742 / 52.1 | element 14 |
| 26 | -69.4158 | 1.4303 | air |  |
| 27 | 58.4451 | 2.4627 | 1.51823 / 59 | element 15 |
| 28 | -25.8181 | d28 | air |  |
| 29 | 72.4141 | 0.7 | 1.525 / 70.3 | element 16 |
| 30 | 13.8805 | d30 | air | asphere |
| 31 | -13.5529 | 0.7 | 1.59282 / 68.6 | element 17 |
| 32 | -19.2053 | d32 | air |  |
| 33 | -30.1017 | 1.3314 | 1.92286 / 20.9 | element 18 |
| 34 | -23.6386 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 5.23312E-05 | 9.21158E-08 | -4.97643E-10 | 4.53955E-12 |
| 24 | 0 | -1.55941E-05 | 0 | 0 | 0 |
| 30 | 0 | -2.0463E-05 | -8.36585E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.56 | mm | 0.0582 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.803 | mm | 0.0832 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6409 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 55.4539 | mm | 0.222 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.803 | mm | 0.0832 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 211.2016 | mm | 0.845 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.803 | mm | 0.106 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
