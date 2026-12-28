# Zoom lens, 17 elements, 24.8 to 67.9 mm, f/2.92

- lens: US11906716B2/example-2
- source: US11906716B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 2.92
- half_field_deg: 42.54 to 16.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/2.92, with a half field of 42.54 to 16.92 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 42.54 | 2 | 21.479 | 9.801 | 5.195 | 2.295 | 5.89 | 11.75486 |
| 2 | 50 | 2.92 | 22.66 | 18.194 | 6.645 | 4.462 | 13.414 | 3.824 | 2 | 26.070702 |
| 3 | 67.9 | 2.92 | 16.92 | 30.046 | 2 | 1.5 | 18.76 | 2.737 | 2.087 | 29.332644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 282.3733 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 123.2365 | 5.647 | 1.7725 / 49.62 | element 2 |
| 3 | 1180.1775 | 0.2 | air |  |
| 4 | 59.2907 | 4.31 | 1.816 / 46.59 | element 3 |
| 5 | 98.9987 | d5 | air |  |
| 6 | 205.3191 | 2 | 1.74389 / 49.53 | element 4, asphere |
| 7 | 19.22 | 9.185 | air |  |
| 8 | -74.7032 | 1.3 | 1.83481 / 42.73 | element 5 |
| 9 | 64.3697 | 0.324 | air |  |
| 10 | 41.9771 | 5.683 | 1.78472 / 25.64 | element 6 |
| 11 | -72.0408 | 4.071 | air |  |
| 12 | -26.6709 | 1.3 | 1.603 / 65.44 | element 7 |
| 13 | -52.5345 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 84.6431 | 3.039 | 1.58913 / 61.15 | element 8, asphere |
| 16 | -4073.6051 | 0.2 | air |  |
| 17 | 42.414 | 5.438 | 1.59319 / 67.9 | element 9 |
| 18 | -143.7473 | d18 | air |  |
| 19 | 74.9775 | 1.3 | 1.738 / 32.33 | element 10 |
| 20 | 20.986 | 9.09 | 1.49782 / 82.57 | element 11 |
| 21 | -48.9247 | d21 | air |  |
| 22 | -23.9603 | 1.2 | 1.738 / 32.33 | element 12 |
| 23 | -52.8529 | 0.955 | air |  |
| 24 | 113.2572 | 5.8 | 1.59349 / 66.99 | element 13 |
| 25 | -32.112 | d25 | air |  |
| 26 | -120.6162 | 3.5 | 1.74389 / 49.53 | element 14 |
| 27 | -50.8923 | d27 | air | asphere |
| 28 | -61.4253 | 3.215 | 1.94595 / 17.98 | element 15 |
| 29 | -34.3446 | 0.2 | air |  |
| 30 | -69.3409 | 1.5 | 1.85108 / 40.12 | element 16, asphere |
| 31 | 72.0715 | 6.683 | air |  |
| 32 | -23.115 | 1.4 | 1.6968 / 55.52 | element 17 |
| 33 | -36.7553 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.34838E-06 | -2.30274E-09 | 1.34342E-12 | 2.08876E-15 |
| 15 | 0 | -4.08736E-06 | 2.82731E-09 | -1.71368E-11 | 2.8158E-14 |
| 27 | 0 | 9.7733E-06 | -1.31611E-08 | 7.02329E-11 | -1.28887E-13 |
| 30 | 0 | -3.68898E-06 | -1.92901E-08 | 3.36794E-11 | -8.19805E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.76 | mm | 0.047 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.54 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.07 | mm | 0.104 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29.33 | mm | 0.117 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
