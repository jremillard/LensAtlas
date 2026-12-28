# Camera lens, 8 elements, 51.6 mm, f/1.44

- lens: US7706087B2/example-4
- source: US7706087B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.44
- half_field_deg: 23.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system and optical apparatus". It has 8
elements and one aspheric surface. The focal length is 51.6 mm at f/1.44, with a half field of 23.09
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
- Half field: 23.09 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.0109 | 5.5 | 1.788001 / 47.37 | element 1 |
| 2 | 318.6937 | 0.1 | air |  |
| 3 | 28.5452 | 5.5 | 1.834807 / 42.71 | element 2 |
| 4 | 39.4106 | 1.6 | air |  |
| 5 | 76.5401 | 1.6 | 1.647689 / 33.79 | element 3 |
| 6 | 18.4793 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -18.4961 | 1.8 | 1.805181 / 25.42 | element 4 |
| 9 | 31837.273 | 6.5 | 1.804 / 46.57 | element 5 |
| 10 | -30.3764 | 0.2 | air |  |
| 11 | 5077.4803 | 4.5 | 1.834807 / 42.71 | element 6 |
| 12 | -42.7967 | 0.1 | air |  |
| 13 | -137.6466 | 0.1 | 1.55281 / 37.63 | element 7, asphere |
| 14 | -137.6466 | 4.5 | 1.804 / 46.57 | element 8 |
| 15 | -51.5585 | 38.509953 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.3686E-06 | -1.4624E-10 | -4.6597E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5097 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.09 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
