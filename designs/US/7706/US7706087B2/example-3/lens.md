# Camera lens, 8 elements, 51.6 mm, f/1.44

- lens: US7706087B2/example-3
- source: US7706087B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.44
- half_field_deg: 23.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system and optical apparatus". It has 8
elements and one aspheric surface. The focal length is 51.6 mm at f/1.44, with a half field of 23.08
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.08 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.6058 | 5.5 | 1.772499 / 49.6 | element 1 |
| 2 | 296.7518 | 0.1 | air |  |
| 3 | 29.117 | 5.5 | 1.882997 / 40.76 | element 2 |
| 4 | 39.4902 | 1.6 | air |  |
| 5 | 73.068 | 1.6 | 1.647689 / 33.79 | element 3 |
| 6 | 18.4729 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -18.3644 | 1.8 | 1.784696 / 26.29 | element 4 |
| 9 | 342.0979 | 6.5 | 1.804 / 46.57 | element 5 |
| 10 | -30.5985 | 0.2 | air |  |
| 11 | 9394.486 | 4.5 | 1.834807 / 42.71 | element 6 |
| 12 | -43.3481 | 0.1 | air |  |
| 13 | -123.7741 | 0.1 | 1.55281 / 37.63 | element 7, asphere |
| 14 | -123.7741 | 4.5 | 1.772499 / 49.6 | element 8 |
| 15 | -48.5167 | 38.502008 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.7219E-06 | 7.4832E-10 | -2.5366E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5022 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.08 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
