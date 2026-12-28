# Zoom lens, 8 elements, 14.489 to 40.532 mm, f/3.64 to 5.83

- lens: US9432586B2/embodiment-6
- source: US9432586B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.489 to 40.532
- f_number: 3.64 to 5.83
- half_field_deg: 39.95 to 14.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 8 elements and 4 aspheric
surfaces. The focal length is 14.489 to 40.532 mm at f/3.64 to 5.83, with a half field of 39.95 to
14.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4891 | 3.64044 | 39.9487 | 22.799 | 1.7859 | 8.0712 | 14.21114 |
| 2 | 24.2335 | 5.20117 | 24.3437 | 9.0451 | 4.5762 | 13.0447 | 14.200664 |
| 3 | 40.5318 | 5.82525 | 14.7231 | 0.82 | 8.3453 | 21.3518 | 14.201129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.4929 | 0.8 | 1.6968 / 55.5 | element 1 |
| 2 | 10.605 | 4.6586 | air | asphere |
| 3 | 17.94 | 2.2893 | 1.6355 / 23.9 | element 2 |
| 4 | 29.7554 | d4 | air | asphere |
| 5 | 12.6537 | 2.0441 | 1.80755 / 40.9 | element 3, asphere |
| 6 | -124.3238 | 1.0225 | air | asphere |
| 7 | infinity | 2.1283 | air | stop |
| 8 | -35.0453 | 0.5 | 1.8061 / 33.3 | element 4 |
| 9 | 8.5657 | 2.6552 | 1.48749 / 70.4 | element 5 |
| 10 | -14.0803 | 1 | air |  |
| 11 | 29.6413 | 1.5 | 1.8042 / 46.5 | element 6 |
| 12 | 239.6577 | d12 | air |  |
| 13 | -88.7001 | 0.6 | 1.68893 / 31.2 | element 7 |
| 14 | 14.9485 | d14 | air |  |
| 15 | 47.3053 | 3.4948 | 1.90366 / 31.3 | element 8 |
| 16 | -78.4668 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.68661 | 1.44302E-04 | 2.63758E-07 | -4.46067E-09 | 3.62473E-11 |
| 4 | -1.6869 | -1.47342E-05 | -7.88699E-08 | 1.80175E-09 | -1.76479E-11 |
| 5 | 0.0407085 | -3.95405E-05 | 4.6169E-06 | -2.21353E-07 | 4.44629E-09 |
| 6 | 0 | 2.04089E-05 | 4.63968E-06 | -2.39904E-07 | 5.04869E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4891 | mm | 0.058 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.21116 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9487 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 24.2335 | mm | 0.0969 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.20067 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 40.5318 | mm | 0.162 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.20108 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
