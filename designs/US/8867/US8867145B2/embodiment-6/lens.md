# Zoom lens, 12 elements, 14.4 to 43.416 mm, f/3.63 to 5.71

- lens: US8867145B2/embodiment-6
- source: US8867145B2
- example: Embodiment 6, TABLE-US-00032 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 43.416
- f_number: 3.63 to 5.71
- half_field_deg: 39.79 to 13.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus, and camera system". It has 12 elements and 2 aspheric surfaces. The focal length is 14.4
to 43.416 mm at f/3.63 to 5.71, with a half field of 39.79 to 13.74 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.3998 | 3.62556 | 39.7851 | 0.4 | 3.47 | 11.5568 | 23.465322 |
| 2 | 25.0031 | 4.79091 | 23.4171 | 7.9148 | 3.3706 | 5.9663 | 33.251053 |
| 3 | 43.4155 | 5.70944 | 13.7449 | 16.0673 | 3.6362 | 2.1337 | 46.042766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.9885 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 24.9514 | 0.7 | air |  |
| 3 | 25.3257 | 5.2739 | 1.58913 / 61.3 | element 2 |
| 4 | -1117.0955 | d4 | air |  |
| 5 | 36.5927 | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 9.8893 | 5.02 | air |  |
| 7 | -49.582 | 0.7 | 1.7725 / 49.6 | element 4 |
| 8 | 15.1914 | 0.2 | air |  |
| 9 | 13.7487 | 2.7019 | 1.84666 / 23.8 | element 5 |
| 10 | 289.9846 | d10 | air |  |
| 11 | -11.944 | 0.7 | 1.713 / 53.9 | element 6 |
| 12 | -20.1638 | d12 | air |  |
| 13 | 597.6645 | 1.5 | 1.713 / 53.9 | element 7 |
| 14 | -44.155 | 1.5 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 16.1022 | 3.1865 | 1.62299 / 58.1 | element 8 |
| 17 | -14.8084 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 392.1724 | 8.758 | air |  |
| 19 | 103.7293 | 1.5604 | 1.52996 / 55.8 | element 10, asphere |
| 20 | -107.791 | 0.1879 | air | asphere |
| 21 | 16.6442 | 4 | 1.48749 / 70.4 | element 11 |
| 22 | -12.7481 | 0.6828 | air |  |
| 23 | -11.1369 | 0.8 | 1.7725 / 49.6 | element 12 |
| 24 | -133.8418 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 3.66811E-04 | 1.81869E-06 | -6.63412E-09 | 7.91954E-11 |
| 20 | 0 | 3.72321E-04 | 2.25209E-06 | 4.28346E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3998 | mm | 0.0576 | printed | TABLE-US-00032 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.46462 | mm | 0.0939 | printed | TABLE-US-00032 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7851 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00032 or the text next to it |
| f_2 | focal length | position 2 | 25.0031 | mm | 0.1 | printed | TABLE-US-00032 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.24994 | mm | 0.133 | printed | TABLE-US-00032 or the text next to it |
| f_3 | focal length | position 3 | 43.4155 | mm | 0.174 | printed | TABLE-US-00032 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.04101 | mm | 0.184 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
