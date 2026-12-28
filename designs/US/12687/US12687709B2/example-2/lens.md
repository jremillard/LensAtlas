# Camera lens, 16 elements, 102.9 mm, f/2.91

- lens: US12687709B2/example-2
- source: US12687709B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.9
- f_number: 2.91
- half_field_deg: 12.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and one aspheric surface. The focal length is
102.9 mm at f/2.91, with a half field of 12.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.025 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -970.6344 | 3.13 | 1.83481 / 42.73 | element 1 |
| 2 | -155.1786 | 0.2 | air |  |
| 3 | 81.0511 | 1.2 | 1.85451 / 25.15 | element 2 |
| 4 | 39.5973 | 6.92 | 1.59319 / 67.9 | element 3 |
| 5 | 1859.7639 | 0.2 | air |  |
| 6 | 47.279 | 4.1 | 1.59319 / 67.9 | element 4 |
| 7 | 216.5762 | 4.6 | air |  |
| 8 | -224.7372 | 1.1 | 1.5186 / 69.89 | element 5 |
| 9 | 47.2726 | 1.597 | air |  |
| 10 | 121.819 | 1.1 | 1.72047 / 34.71 | element 6 |
| 11 | 29.0024 | 2.61 | 1.94595 / 17.98 | element 7 |
| 12 | 45.9042 | 25.347 | air |  |
| 13 | infinity | 25.096 | air | stop |
| 14 | 78.57 | 2.4 | 1.83481 / 42.73 | element 8 |
| 15 | -637.4162 | 0.2 | air |  |
| 16 | 79.2597 | 1.1 | 1.85451 / 25.15 | element 9 |
| 17 | 32.0633 | 5.3 | 1.59319 / 67.9 | element 10 |
| 18 | -121.6144 | 2.2 | air |  |
| 19 | 152.5421 | 1.1 | 1.95375 / 32.33 | element 11 |
| 20 | 46.0324 | 2 | air |  |
| 21 | 95.1769 | 1.1 | 1.5186 / 69.89 | element 12 |
| 22 | 24.2848 | 3.2 | 1.94595 / 17.98 | element 13 |
| 23 | 29.7026 | 3 | air |  |
| 24 | 36.4143 | 1.1 | 2.00069 / 25.46 | element 14 |
| 25 | 22.729 | 8.21 | 1.8044 / 39.61 | element 15 |
| 26 | 309.1328 | 22.99 | air |  |
| 27 | -23.6207 | 1.5 | 1.5168 / 64.14 | element 16, asphere |
| 28 | -38.5736 | 16.836067 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 27 | 0 | 1.19399E-05 | 2.04728E-08 | -7.55581E-11 | 2.43965E-13 | -1.8636E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.9 | mm | 0.412 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.84 | mm | 0.0674 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.025 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
