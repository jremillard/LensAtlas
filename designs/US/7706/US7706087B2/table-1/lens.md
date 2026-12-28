# Camera lens, 8 elements, 51.61 mm, f/1.44

- lens: US7706087B2/table-1
- source: US7706087B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 1.44
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system and optical apparatus". It has 8
elements and one aspheric surface. The focal length is 51.61 mm at f/1.44, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.3555 | 5 | 1.804 / 46.57 | element 1 |
| 2 | 158.715 | 0.1 | air |  |
| 3 | 27.3795 | 5.5 | 1.834807 / 42.71 | element 2 |
| 4 | 36.9003 | 1.6 | air |  |
| 5 | 45.7517 | 1.6 | 1.698947 / 30.13 | element 3 |
| 6 | 16.8163 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -17.2554 | 1.8 | 1.755199 / 27.51 | element 4 |
| 9 | -153.0397 | 6.5 | 1.754999 / 52.32 | element 5 |
| 10 | -26.6098 | 0.2 | air |  |
| 11 | -50.0504 | 4 | 1.834807 / 42.71 | element 6 |
| 12 | -39.2206 | 0.1 | air |  |
| 13 | 169.3173 | 0.1 | 1.55281 / 37.63 | element 7, asphere |
| 14 | 169.3173 | 5.5 | 1.729157 / 54.68 | element 8 |
| 15 | -42.3874 | 38.47577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.0184E-06 | 7.702E-10 | -9.5209E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.4757 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.0 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
