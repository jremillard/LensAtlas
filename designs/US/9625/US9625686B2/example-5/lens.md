# Zoom lens, 16 elements, 10.3 to 97 mm, f/3.5 to 5.59

- lens: US9625686B2/example-5
- source: US9625686B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 3.5 to 5.59
- half_field_deg: 39.86 to 4.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 16 elements and 2 aspheric surfaces. The
focal length is 10.3 to 97 mm at f/3.5 to 5.59, with a half field of 39.86 to 4.71 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 39.86 | 2.329 | 19.776 | 4.905 | 13.31367 |
| 2 | 50 | 5.2 | 9.025 | 33.14 | 5.702 | 2.3 | 35.576714 |
| 3 | 97 | 5.59 | 4.71 | 44.235 | 2.4 | 2.341 | 42.87654 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.433 | 1.6 | 2.000942 / 28.06 | element 1 |
| 2 | 56.973 | 5.569 | 1.49782 / 82.51 | element 2 |
| 3 | -262.775 | 0.1 | air |  |
| 4 | 50.394 | 4.472 | 1.757194 / 52.03 | element 3 |
| 5 | 230.587 | d5 | air |  |
| 6 | 60.994 | 1.2 | 1.874937 / 35.34 | element 4, asphere |
| 7 | 8.965 | 3.574 | air |  |
| 8 | -18.928 | 1.2 | 1.882997 / 40.76 | element 5 |
| 9 | 40.75 | 0.1 | air |  |
| 10 | 20.638 | 3.681 | 1.831265 / 21.76 | element 6 |
| 11 | -16.433 | 0.539 | air |  |
| 12 | -12.501 | 1.2 | 1.882997 / 40.76 | element 7 |
| 13 | -37.209 | d13 | air |  |
| 14 | 22.437 | 2.755 | 1.747287 / 52.75 | element 8 |
| 15 | -40.608 | 0.5 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | 14.529 | 3.193 | 1.49782 / 82.51 | element 9 |
| 18 | -21.393 | 1.2 | 1.959603 / 22.45 | element 10 |
| 19 | -244.27 | 2.04 | air |  |
| 20 | -109.243 | 1.2 | 1.882997 / 40.76 | element 11 |
| 21 | 11.581 | 2.339 | 1.964773 / 29.62 | element 12 |
| 22 | 31.145 | 1.462 | air |  |
| 23 | -57.166 | 1 | 1.875553 / 35.71 | element 13 |
| 24 | 96.176 | d24 | air |  |
| 25 | 19.938 | 3.197 | 1.59319 / 67.9 | element 14, asphere |
| 26 | -24.778 | 0.1 | air |  |
| 27 | -825.81 | 3.984 | 1.614364 / 38.61 | element 15 |
| 28 | -8.826 | 1.2 | 1.891733 / 39.34 | element 16 |
| 29 | -44.568 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.18E-05 | -7.24E-08 | 6.9E-10 | 5.95E-12 |
| 25 | 0 | -6.37E-05 | 4.69E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.31 | mm | 0.0532 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.86 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.58 | mm | 0.142 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.88 | mm | 0.172 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
