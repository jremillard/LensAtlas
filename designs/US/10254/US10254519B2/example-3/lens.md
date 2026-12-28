# Zoom lens, 19 elements, 116.39 to 175.13 mm, f/3.83 to 5.77

- lens: US10254519B2/example-3
- source: US10254519B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 116.39 to 175.13
- f_number: 3.83 to 5.77
- half_field_deg: 10.73 to 6.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 19 elements and one aspheric
surface. The focal length is 116.39 to 175.13 mm at f/3.83 to 5.77, with a half field of 10.73 to
6.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d25 | d30 | d34 |
|---|---|---|---|---|---|---|
| 1 | 116.39 | 3.83 | 10.73 | 30.403 | 15.509 | 38.518007 |
| 2 | 175.13 | 5.77 | 6.95 | 2.199 | 3.04 | 79.189273 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.131 | 1.7725 / 49.62 | element 1 |
| 2 | -129.8581 | 0.2 | air |  |
| 3 | 159.2004 | 5.581 | 1.603 / 65.44 | element 2 |
| 4 | -50.4624 | 1.58 | 1.84666 / 23.78 | element 3 |
| 5 | -423.0263 | 0.2 | air |  |
| 6 | 55.7159 | 3.9 | 1.7725 / 49.62 | element 4 |
| 7 | 243.5757 | 3 | air |  |
| 8 | -69.8452 | 1.006 | 1.603 / 65.44 | element 5 |
| 9 | 73.124 | 1.682 | air |  |
| 10 | -827.3615 | 3.653 | 1.84666 / 23.78 | element 6 |
| 11 | -55.8752 | 0.2 | air |  |
| 12 | -201.3067 | 1 | 1.71999 / 50.27 | element 7 |
| 13 | 54.7447 | 17.552 | air |  |
| 14 | infinity | 7.816 | air | stop |
| 15 | 626.2833 | 3.492 | 1.58913 / 61.22 | element 8 |
| 16 | -60.5344 | 0.225 | air |  |
| 17 | 275.4572 | 4.538 | 1.60311 / 60.69 | element 9 |
| 18 | -36.3111 | 1.69 | 1.85026 / 32.35 | element 10 |
| 19 | -55.7777 | 2 | air |  |
| 20 | -79.7866 | 1.156 | 1.804 / 46.6 | element 11 |
| 21 | 28.1558 | 4.209 | 1.84666 / 23.78 | element 12 |
| 22 | 113.8989 | 1.972 | air |  |
| 23 | -73.0265 | 3.127 | 1.834 / 37.18 | element 13 |
| 24 | -38.5145 | 1 | 1.66446 / 35.87 | element 14 |
| 25 | 136.159 | d25 | air |  |
| 26 | 58.3764 | 5 | 1.59255 / 67.86 | element 15, asphere |
| 27 | -196.518 | 1.638 | air |  |
| 28 | 160.7431 | 13.067 | 1.64 / 60.2 | element 16 |
| 29 | -37.6541 | 1.956 | 1.84666 / 23.78 | element 17 |
| 30 | -95.8035 | d30 | air |  |
| 31 | -1973.3196 | 7.846 | 1.84666 / 23.78 | element 18 |
| 32 | -46.2978 | 2.03 | air |  |
| 33 | -40.3836 | 1.338 | 1.801 / 34.92 | element 19 |
| 34 | 62.1261 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | -1.2596 | -2.88791E-07 | 5.11555E-10 | 9.51239E-13 | -4.65932E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 116.39 | mm | 0.466 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 10.73 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 175.13 | mm | 0.701 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 79.19 | mm | 0.317 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
