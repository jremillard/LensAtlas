# Zoom lens, 15 elements, 10.3 to 97 mm, f/3.5 to 5.63

- lens: US9625686B2/example-6
- source: US9625686B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 3.5 to 5.63
- half_field_deg: 39.85 to 4.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 15 elements and 2 aspheric surfaces. The
focal length is 10.3 to 97 mm at f/3.5 to 5.63, with a half field of 39.85 to 4.71 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 39.855 | 2.328 | 19.888 | 6.801 | 0.1 | 13.250299 |
| 2 | 50 | 5.17 | 9.01 | 34.196 | 5.725 | 3.5 | 1.265 | 33.662768 |
| 3 | 97 | 5.63 | 4.715 | 44.867 | 2.4 | 3.502 | 1.411 | 41.711562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130 | 1.6 | 1.97755 / 30.05 | element 1 |
| 2 | 53.215 | 5.87 | 1.49782 / 82.51 | element 2 |
| 3 | -301.577 | 0.1 | air |  |
| 4 | 49.766 | 4.706 | 1.762484 / 51.33 | element 3 |
| 5 | 285.082 | d5 | air |  |
| 6 | 55.053 | 1.2 | 1.875647 / 35.77 | element 4, asphere |
| 7 | 8.92 | 3.605 | air |  |
| 8 | -18.863 | 1.2 | 1.882997 / 40.76 | element 5 |
| 9 | 38.238 | 0.1 | air |  |
| 10 | 20.86 | 3.659 | 1.830156 / 21.81 | element 6 |
| 11 | -16.64 | 0.611 | air |  |
| 12 | -12.286 | 1.2 | 1.882997 / 40.76 | element 7 |
| 13 | -32.821 | d13 | air |  |
| 14 | 22.276 | 2.832 | 1.723962 / 54.17 | element 8 |
| 15 | -39.179 | 0.5 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | 14.822 | 3.235 | 1.49782 / 82.51 | element 9 |
| 18 | -21.4 | 1.2 | 1.966413 / 23.23 | element 10 |
| 19 | 294.782 | 2.124 | air |  |
| 20 | -97.585 | 1.2 | 1.8811 / 39.35 | element 11 |
| 21 | 10.629 | 2.457 | 1.993396 / 28.92 | element 12 |
| 22 | 30.804 | d22 | air |  |
| 23 | 24.645 | 2.816 | 1.59319 / 67.9 | element 13, asphere |
| 24 | -36.143 | d24 | air |  |
| 25 | -1303.485 | 3.95 | 1.60281 / 40.36 | element 14 |
| 26 | -8.782 | 1.2 | 1.897219 / 38.51 | element 15 |
| 27 | -45.532 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.59E-05 | -5.02E-08 | 1.14E-10 | 9.01E-12 |
| 23 | 0 | -4.32E-05 | 2.52E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.25 | mm | 0.053 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.855 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.66 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.71 | mm | 0.167 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
