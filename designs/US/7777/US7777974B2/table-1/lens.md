# Camera lens, 11 elements, 61 mm, f/2.88

- lens: US7777974B2/table-1
- source: US7777974B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 61
- f_number: 2.88
- half_field_deg: 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Macro lens, optical apparatus, and method for
manufacturing the macro lens". It has 11 elements and one aspheric surface. The focal length is 61
mm at f/2.88, with a half field of 19.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.577 | 1.6 | 1.755 / 52.29 | element 1 |
| 2 | 20.99 | 3 | air |  |
| 3 | 25.493 | 4.5 | 1.816 / 46.63 | element 2 |
| 4 | -131.416 | 0.1 | air |  |
| 5 | 22.565 | 2.8 | 1.6516 / 58.54 | element 3 |
| 6 | 56.814 | 1.5 | air |  |
| 7 | 638.364 | 1.1 | 1.62004 / 36.3 | element 4 |
| 8 | 17.844 | 3.2 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | -28.971 | 1 | 1.72825 / 28.46 | element 5 |
| 11 | 182.076 | 4.8 | 1.6968 / 55.52 | element 6 |
| 12 | -25.71 | 0.1 | air |  |
| 13 | 527.863 | 2.9 | 1.717 / 47.93 | element 7 |
| 14 | -49.997 | 1.2 | air |  |
| 15 | -152.015 | 2.5 | 1.84666 / 23.78 | element 8 |
| 16 | -29.039 | 2 | 1.804 / 46.58 | element 9 |
| 17 | 31.559 | 6.5 | air | asphere |
| 18 | 50.834 | 6.5 | 1.804 / 46.58 | element 10 |
| 19 | -37.67 | 2 | 1.84666 / 23.78 | element 11 |
| 20 | -145.491 | 39.989285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | 0 | -2.4716E-06 | -1.4235E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 61 | mm | 0.244 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 40 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.6 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
