# Zoom lens, 19 elements, 56.5 to 293.99 mm, f/4.5 to 5.88

- lens: US8339713B2/example-5
- source: US8339713B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.5 to 293.99
- f_number: 4.5 to 5.88
- half_field_deg: 14.67 to 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 19 elements with spherical surfaces only. The focal
length is 56.5 to 293.99 mm at f/4.5 to 5.88, with a half field of 14.67 to 2.79 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 56.5 | 4.5 | 14.67 | 2.97 | 43.61 | 2.9 | 13.6 | 42.043596 |
| 2 | 132 | 5.13 | 6.15 | 47.15 | 31.81 | 1.17 | 7 | 62.202832 |
| 3 | 293.99 | 5.88 | 2.79 | 57.61 | 1.1 | 1 | 10.12 | 90.171598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.0915 | 4 | 1.58913 / 61.13 | element 1 |
| 2 | -638.686 | 0.2 | air |  |
| 3 | 94.8774 | 1.6 | 1.80518 / 25.42 | element 2 |
| 4 | 64.8456 | 5.63 | 1.49782 / 82.56 | element 3 |
| 5 | 516.7029 | d5 | air |  |
| 6 | -330.2957 | 1.2 | 1.744 / 44.79 | element 4 |
| 7 | 29.7015 | 2.86 | air |  |
| 8 | 31.7988 | 2.85 | 1.84666 / 23.78 | element 5 |
| 9 | 61.3115 | 4.64 | air |  |
| 10 | -86.2506 | 2.69 | 1.9503 / 29.37 | element 6 |
| 11 | -38.7665 | 1.2 | 1.62041 / 60.32 | element 7 |
| 12 | -204.569 | 1.43 | air |  |
| 13 | -54.3223 | 1.2 | 1.744 / 44.79 | element 8 |
| 14 | -1429.453 | d14 | air |  |
| 15 | 91.9069 | 2.94 | 1.6968 / 55.53 | element 9 |
| 16 | -192.3532 | 0.2 | air |  |
| 17 | 64.9048 | 2.64 | 1.58913 / 61.16 | element 10 |
| 18 | 385.2001 | 0.2 | air |  |
| 19 | 41.6613 | 5.4 | 1.49782 / 82.56 | element 11 |
| 20 | -54.4396 | 1.2 | 1.8044 / 39.58 | element 12 |
| 21 | 71.3743 | 1.42 | air |  |
| 22 | infinity | 10.44 | air | stop |
| 23 | -167.2881 | 1.59 | 1.58913 / 61.16 | element 13 |
| 24 | -113.9496 | d24 | air |  |
| 25 | -1216.0789 | 1.2 | 1.744 / 44.79 | element 14 |
| 26 | 31.1523 | 5.72 | 1.5098 / 68.08 | element 15 |
| 27 | -58.8789 | 0.2 | air |  |
| 28 | 84.51 | 2.98 | 1.62041 / 60.32 | element 16 |
| 29 | -131.5135 | d29 | air |  |
| 30 | 784.2672 | 1.2 | 1.80217 / 43.78 | element 17 |
| 31 | 34.0761 | 1.9 | air |  |
| 32 | 33.1208 | 4.61 | 1.62004 / 36.26 | element 18 |
| 33 | -33.2986 | 2.94 | air |  |
| 34 | -28.7135 | 1.2 | 1.7725 / 49.6 | element 19 |
| 35 | 118.6789 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.5 | mm | 0.226 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42 | mm | 0.168 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.67 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 132 | mm | 0.528 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.12 | mm | 0.248 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 293.99 | mm | 1.18 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90.03 | mm | 0.36 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
