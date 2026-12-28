# Zoom lens, 17 elements, 115.93 to 174.15 mm, f/3.8 to 5.71

- lens: US10254519B2/example-4
- source: US10254519B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 115.93 to 174.15
- f_number: 3.8 to 5.71
- half_field_deg: 10.29 to 6.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 17 elements and one aspheric
surface. The focal length is 115.93 to 174.15 mm at f/3.8 to 5.71, with a half field of 10.29 to
6.99 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d22 | d27 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 115.93 | 3.8 | 10.29 | 24.949 | 30.219 | 15.815 | 38.518636 |
| 2 | 174.15 | 5.71 | 6.99 | 24.979 | 2.532 | 5.756 | 76.263224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6376.5923 | 4.428 | 1.72916 / 54.61 | element 1 |
| 2 | -128.2117 | 0.2 | air |  |
| 3 | 102.7234 | 9.148 | 1.603 / 65.44 | element 2 |
| 4 | -63.2808 | 1 | 1.80518 / 25.45 | element 3 |
| 5 | 744.5864 | 0.2 | air |  |
| 6 | 60.4723 | 5.272 | 1.744 / 44.81 | element 4 |
| 7 | 308.9542 | 3.27 | air |  |
| 8 | -76.5992 | 1 | 1.64 / 60.2 | element 5 |
| 9 | 61.2952 | 2.164 | air |  |
| 10 | 4222.7376 | 4.111 | 1.84666 / 23.78 | element 6 |
| 11 | -58.0587 | 0.2 | air |  |
| 12 | -130.682 | 1 | 1.7725 / 49.62 | element 7 |
| 13 | 71.4489 | d13 | air |  |
| 14 | 261.5468 | 3.751 | 1.59319 / 67.9 | element 8 |
| 15 | -63.3134 | 0.755 | air |  |
| 16 | -77.7049 | 4.739 | 1.603 / 65.44 | element 9 |
| 17 | -24.2435 | 2.329 | 1.85026 / 32.35 | element 10 |
| 18 | -36.1636 | 1 | air |  |
| 19 | infinity | 3.401 | air | stop |
| 20 | -43.412 | 3.116 | 1.84666 / 23.78 | element 11 |
| 21 | -26.6018 | 1 | 1.6779 / 55.35 | element 12 |
| 22 | 75.2323 | d22 | air |  |
| 23 | 55.1799 | 5 | 1.59255 / 67.86 | element 13, asphere |
| 24 | -270.1302 | 2.293 | air |  |
| 25 | 165.7491 | 10.749 | 1.63854 / 55.34 | element 14 |
| 26 | -31.0516 | 3.516 | 1.84666 / 23.78 | element 15 |
| 27 | -72.1497 | d27 | air |  |
| 28 | -142.2048 | 5.236 | 1.80518 / 25.45 | element 16 |
| 29 | -38.0134 | 2.703 | air |  |
| 30 | -33.9659 | 1 | 1.8061 / 40.97 | element 17 |
| 31 | 88.2424 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -1.0509 | -1.50426E-07 | 1.75966E-09 | -1.52697E-11 | 3.52037E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 115.93 | mm | 0.464 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 10.29 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 174.15 | mm | 0.697 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.27 | mm | 0.305 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 20.6148): printed Ymax 21.60 does not fit the printed 2ω
  20.58° at f 115.93; the table gives 20.61.
