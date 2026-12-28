# Zoom lens, 12 elements, 4.45 to 206.902 mm, f/2.9 to 6.1

- lens: US9904042B2/embodiment-5
- source: US9904042B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 206.902
- f_number: 2.9 to 6.1
- half_field_deg: 41.99 to 1.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device and camera". It has 12 elements and 4 aspheric surfaces. The focal length is
4.45 to 206.902 mm at f/2.9 to 6.1, with a half field of 41.99 to 1.06 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.90073 | 41.9908 | 0.7 | 38 | 4.0137 | 4 | 6.5734 | 1.178085 |
| 2 | 30.3448 | 4.76104 | 7.1947 | 38 | 9.1383 | 19.7354 | 5 | 2.1399 | 1.209709 |
| 3 | 206.9017 | 6.09964 | 1.0634 | 65.1258 | 1.5 | 11.574 | 29.4323 | 2.5681 | 1.124138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.7487 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 50.333 | 4.7456 | 1.497 / 81.6 | element 2 |
| 3 | -605.3968 | 0.2 | air |  |
| 4 | 46.6192 | 3.4519 | 1.59282 / 68.6 | element 3 |
| 5 | 150.1864 | d5 | air |  |
| 6 | 67.977 | 1 | 1.8042 / 46.5 | element 4 |
| 7 | 8.2248 | 5.3215 | air |  |
| 8 | -17.4826 | 0.7 | 1.8042 / 46.5 | element 5 |
| 9 | 44.7636 | 0.2 | air |  |
| 10 | 23.2259 | 1.8795 | 1.94595 / 18 | element 6 |
| 11 | -191.0307 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 10.4437 | 2.8884 | 1.60602 / 57.4 | element 7, asphere |
| 14 | -29.9132 | 1.3748 | air | asphere |
| 15 | -487.2325 | 1.4122 | 1.497 / 81.6 | element 8 |
| 16 | -30.8298 | 0.5 | 1.8061 / 33.3 | element 9 |
| 17 | 11.021 | 0.7969 | air |  |
| 18 | 17.9494 | 2.614 | 1.497 / 81.6 | element 10 |
| 19 | -11.5864 | d19 | air |  |
| 20 | -75.0218 | 1 | 1.497 / 81.6 | element 11 |
| 21 | 15.8085 | d21 | air |  |
| 22 | 20.0292 | 2.0364 | 1.5441 / 56.1 | element 12, asphere |
| 23 | -27.4543 | d23 | air | asphere |
| 24 | infinity | 1 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.60976 | 1.04725E-04 | 2.12223E-07 | 1.45232E-08 | -1.24938E-09 |
| 14 | 0 | 1.42668E-04 | -5.82692E-08 | -9.34423E-09 | -1.0107E-09 |
| 22 | 0 | -1.44465E-04 | -7.23537E-06 | 1.18316E-06 | -2.43212E-08 |
| 23 | 0 | -1.02402E-04 | -1.34449E-05 | 1.85128E-06 | -3.97456E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.17818 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.9908 deg, position 1 | 3.408 | mm | 0.0682 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 30.3448 | mm | 0.121 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.21026 | mm | 0.0152 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 206.9017 | mm | 0.828 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.12781 | mm | 0.103 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
