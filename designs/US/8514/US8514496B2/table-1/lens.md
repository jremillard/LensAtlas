# Zoom lens, 14 elements, 18.6 to 131.23 mm, f/3.6 to 5.79

- lens: US8514496B2/table-1
- source: US8514496B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 131.23
- f_number: 3.6 to 5.79
- half_field_deg: 38.41 to 6.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "High zoom-ratio zoom lens
system". It has 14 elements and 2 aspheric surfaces. The focal length is 18.6 to 131.23 mm at f/3.6
to 5.79, with a half field of 38.41 to 6.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 38.41 | 2.232 | 18.246 | 6.787 | 38.864712 |
| 2 | 69.9 | 5.19 | 11.21 | 32.046 | 5.844 | 2.443 | 63.211372 |
| 3 | 131.23 | 5.79 | 6.06 | 43.221 | 1.29 | 2 | 72.37722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.234 | 1.8 | 1.80518 / 25.5 | element 1 |
| 2 | 56.449 | 8.305 | 1.48749 / 70.4 | element 2 |
| 3 | -720.37 | 0.15 | air |  |
| 4 | 48.733 | 5.258 | 1.6968 / 55.5 | element 3 |
| 5 | 155.193 | d5 | air |  |
| 6 | 156.101 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 129.644 | 1.25 | 1.83481 / 42.7 | element 5 |
| 8 | 12.172 | 5.585 | air |  |
| 9 | -33.583 | 1.34 | 1.83481 / 42.7 | element 6 |
| 10 | 49 | 0.515 | air |  |
| 11 | 29.705 | 3.641 | 1.84666 / 23.8 | element 7 |
| 12 | -29.705 | 0.712 | air |  |
| 13 | -20.403 | 1.25 | 1.7725 / 49.6 | element 8 |
| 14 | -115.732 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 51.303 | 2.349 | 1.48749 / 70.4 | element 9 |
| 17 | -51.303 | 0.566 | air |  |
| 18 | 23.522 | 3.301 | 1.48749 / 70.4 | element 10 |
| 19 | -653.902 | 0.98 | air |  |
| 20 | -34.497 | 1.3 | 1.70154 / 41.2 | element 11 |
| 21 | 860.468 | d21 | air |  |
| 22 | 25.162 | 3.881 | 1.497 / 81.6 | element 12 |
| 23 | -40.887 | 1.858 | air |  |
| 24 | -2060.077 | 2.014 | 1.8045 / 39.6 | element 13 |
| 25 | 14.881 | 5 | 1.58636 / 60.9 | element 14 |
| 26 | -78.231 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.513E-05 | -9.914E-08 | 4.454E-10 | -9.618E-13 |
| 26 | 0 | 3.671E-05 | 3.789E-08 | 7.307E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.867 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.41 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 69.9 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.22 | mm | 0.253 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.21 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 131.23 | mm | 0.525 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.385 | mm | 0.29 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.06 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
