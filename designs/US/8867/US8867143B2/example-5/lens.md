# Zoom lens, 19 elements, 24.7 to 60.07 mm, f/4.12

- lens: US8867143B2/example-5
- source: US8867143B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 60.07
- f_number: 4.12
- half_field_deg: 41.22 to 19.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements and 2 aspheric surfaces. The focal length is 24.7 to 60.07
mm at f/4.12, with a half field of 41.22 to 19.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d23 | d28 | d33 | d36 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.12 | 41.22 | 1.21 | 30.35 | 0.5 | 3.35 | 14.34 | 1.28 | 38.28 |
| 2 | 39.95 | 4.12 | 28.44 | 18.54 | 10.99 | 2.19 | 4.02 | 12.17 | 2.78 | 48.44 |
| 3 | 60.07 | 4.12 | 19.81 | 31.16 | 0.46 | 0.98 | 4.06 | 11.52 | 3.45 | 62.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6701.597 | 1.8 | 1.85026 / 32.3 | element 1 |
| 2 | 58.356 | 9 | 1.7495 / 35.3 | element 2 |
| 3 | 333.062 | 0.15 | air |  |
| 4 | 54.018 | 8 | 1.51742 / 52.4 | element 3 |
| 5 | 404.569 | d5 | air |  |
| 6 | 52.391 | 1.3 | 1.72903 / 54 | element 4, asphere |
| 7 | 15.176 | 12.83 | air |  |
| 8 | -34.144 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 44.099 | 0.15 | air |  |
| 10 | 34.239 | 6.1 | 1.71736 / 29.5 | element 6 |
| 11 | -37.536 | 1.5 | air |  |
| 12 | -25.658 | 1.2 | 1.80809 / 22.8 | element 7 |
| 13 | -35.12 | d13 | air |  |
| 14 | infinity | 1 | air |  |
| 15 | 143.496 | 3 | 1.43875 / 94.9 | element 8 |
| 16 | -44.691 | d16 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 243.24 | 1.35 | 2.00069 / 25.5 | element 9 |
| 19 | 25.817 | 0.71 | air |  |
| 20 | 31.104 | 3.96 | 1.72047 / 34.7 | element 10 |
| 21 | -72.399 | 0.15 | air |  |
| 22 | 27.381 | 2.5 | 1.497 / 81.5 | element 11 |
| 23 | 58.874 | d23 | air |  |
| 24 | -70.714 | 1.23 | 1.62041 / 60.3 | element 12 |
| 25 | 310.123 | 1.56 | air |  |
| 26 | -57.828 | 1.5 | 1.883 / 40.8 | element 13 |
| 27 | 69.622 | 4.53 | 1.72825 / 28.5 | element 14 |
| 28 | -35.007 | d28 | air |  |
| 29 | 91.609 | 5 | 1.497 / 81.5 | element 15 |
| 30 | -32.703 | 0.5 | air |  |
| 31 | 55.515 | 5.8 | 1.59282 / 68.6 | element 16 |
| 32 | -27.961 | 1.14 | 1.80518 / 25.4 | element 17 |
| 33 | -1453.64 | d33 | air |  |
| 34 | 66.8 | 5.38 | 1.76182 / 26.5 | element 18 |
| 35 | -22.815 | 1.5 | 1.834 / 37.2 | element 19 |
| 36 | 25.96 | d36 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.59711E-06 | -5.83894E-10 | 1.29909E-12 | 1.5423E-14 |
| 36 | 0 | 1.43261E-06 | -2.41409E-08 | 2.48719E-10 | -1.00577E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.28 | mm | 0.153 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 39.95 | mm | 0.16 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.44 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.44 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 60.07 | mm | 0.24 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.68 | mm | 0.251 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.81 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.5636), `ih_2` (calculated 22.0964), `ih_3` (calculated
  22.3907): the printed height is that without distortion.
