# Camera lens, 16 elements, 102.86 mm, f/2.89

- lens: US12687709B2/example-1
- source: US12687709B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.86
- f_number: 2.89
- half_field_deg: 12.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and one aspheric surface. The focal length is
102.86 mm at f/2.89, with a half field of 12.03 degrees.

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
- Half field: 12.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1598.6404 | 3.33 | 1.83481 / 42.73 | element 1 |
| 2 | -179.4707 | 0.2 | air |  |
| 3 | 80.9451 | 1.2 | 1.85451 / 25.15 | element 2 |
| 4 | 38.973 | 7.07 | 1.59319 / 67.9 | element 3 |
| 5 | 865.5813 | 0.2 | air |  |
| 6 | 47.0836 | 4.57 | 1.59319 / 67.9 | element 4 |
| 7 | 210.081 | 3.662 | air |  |
| 8 | -242.9579 | 1.1 | 1.5186 / 69.89 | element 5 |
| 9 | 48.3271 | 1.613 | air |  |
| 10 | 122.3852 | 1.1 | 1.72047 / 34.71 | element 6 |
| 11 | 28.609 | 2.66 | 1.94595 / 17.98 | element 7 |
| 12 | 44.8866 | 25.484 | air |  |
| 13 | infinity | 24.986 | air | stop |
| 14 | 85.768 | 2.4 | 1.83481 / 42.72 | element 8 |
| 15 | -644.4854 | 0.2 | air |  |
| 16 | 79.2129 | 1.1 | 1.85451 / 25.15 | element 9 |
| 17 | 32.895 | 5.48 | 1.59319 / 67.9 | element 10 |
| 18 | -109.8711 | 2.206 | air |  |
| 19 | 163.4895 | 1.1 | 1.95375 / 32.33 | element 11 |
| 20 | 45.674 | 1.84 | air |  |
| 21 | 85.0464 | 1.1 | 1.5186 / 69.89 | element 12 |
| 22 | 23.897 | 3.21 | 1.94595 / 17.98 | element 13 |
| 23 | 29.2234 | 2.983 | air |  |
| 24 | 34.9435 | 1.5 | 2.00069 / 25.46 | element 14 |
| 25 | 21.6656 | 8.8 | 1.8044 / 39.61 | element 15 |
| 26 | 250.8917 | 21.97 | air |  |
| 27 | -26.4605 | 1.53 | 1.5168 / 64.14 | element 16, asphere |
| 28 | -47.3182 | 16.782085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 27 | 0 | 9.61768E-06 | 1.56877E-08 | -4.92862E-11 | 1.29299E-13 | -7.4654E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.86 | mm | 0.411 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.78 | mm | 0.0671 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.03 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.9945): the printed height is that without distortion.
- Corrected on 2026-12-30: the aspheric term A10 of surface 27 is 1.29299E-13; the patent prints a
  minus sign. Traced with TrueRay, the light spots from the middle to the edge of the field are then
  3.8, 6.9, 14, 38 micrometers (rms radius); with the printed value they are 3.8, 14, 133, 1910. The
  printed height of the picture, 21.7, comes out too (21.71 instead of 22.99). No other single wrong
  digit, sign or power of ten in the table does as well, and the printed focal length does not
  depend on this value.
