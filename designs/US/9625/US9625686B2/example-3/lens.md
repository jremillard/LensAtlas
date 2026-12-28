# Zoom lens, 15 elements, 10.3 to 97 mm, f/3.5 to 5.6

- lens: US9625686B2/example-3
- source: US9625686B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 3.5 to 5.6
- half_field_deg: 39.85 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 15 elements and 2 aspheric surfaces. The
focal length is 10.3 to 97 mm at f/3.5 to 5.6, with a half field of 39.85 to 4.68 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 39.855 | 2.319 | 19.087 | 6.245 | 14.013251 |
| 2 | 50 | 5.2 | 8.95 | 39.217 | 5.422 | 3.394 | 36.640973 |
| 3 | 97 | 5.6 | 4.685 | 52.463 | 2.4 | 3.481 | 44.300608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.891 | 1.6 | 1.95 / 29.37 | element 1 |
| 2 | 69.549 | 5.925 | 1.49782 / 82.51 | element 2 |
| 3 | -183.905 | 0.1 | air |  |
| 4 | 56.184 | 4.388 | 1.729157 / 54.66 | element 3 |
| 5 | 198.836 | d5 | air |  |
| 6 | 41.829 | 1.2 | 1.882997 / 40.76 | element 4, asphere |
| 7 | 8.946 | 3.756 | air |  |
| 8 | -17.431 | 1.2 | 1.864742 / 41.92 | element 5 |
| 9 | 38.456 | 0.1 | air |  |
| 10 | 20.545 | 3.705 | 1.84666 / 23.78 | element 6 |
| 11 | -15.937 | 0.629 | air |  |
| 12 | -11.749 | 1.2 | 1.882997 / 40.76 | element 7 |
| 13 | -35.044 | d13 | air |  |
| 14 | 24.738 | 2.73 | 1.754999 / 52.31 | element 8 |
| 15 | -36.975 | 0.5 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | 14.497 | 3.278 | 1.49782 / 82.51 | element 9 |
| 18 | -19.591 | 1.2 | 1.851149 / 25.12 | element 10 |
| 19 | 97.099 | 2.184 | air |  |
| 20 | -105.628 | 1.2 | 1.875733 / 41.21 | element 11 |
| 21 | 8.299 | 2.78 | 1.93996 / 33.32 | element 12 |
| 22 | 26.001 | d22 | air |  |
| 23 | 20.461 | 3.205 | 1.49782 / 82.51 | element 13, asphere |
| 24 | -22.765 | 0.1 | air |  |
| 25 | 175.793 | 3.93 | 1.616359 / 38.32 | element 14 |
| 26 | -9.172 | 1.2 | 1.883682 / 40.65 | element 15 |
| 27 | -65.712 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.28E-05 | 5.16E-08 | -8.45E-10 | 2.36E-11 |
| 23 | 0 | -5.71E-05 | 2.7E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.01 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.855 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.64 | mm | 0.147 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.3 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
