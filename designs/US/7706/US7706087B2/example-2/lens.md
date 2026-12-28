# Camera lens, 8 elements, 51.6 mm, f/1.44

- lens: US7706087B2/example-2
- source: US7706087B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.44
- half_field_deg: 23.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system and optical apparatus". It has 8
elements and one aspheric surface. The focal length is 51.6 mm at f/1.44, with a half field of 23.12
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
- Half field: 23.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.638 | 5.5 | 1.804 / 46.57 | element 1 |
| 2 | 345.6367 | 0.1 | air |  |
| 3 | 29.2487 | 5.5 | 1.834807 / 42.71 | element 2 |
| 4 | 40.6547 | 1.8 | air |  |
| 5 | 87.867 | 1.6 | 1.647689 / 33.79 | element 3 |
| 6 | 18.7104 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -18.4227 | 1.8 | 1.805181 / 25.42 | element 4 |
| 9 | -486.201 | 6.5 | 1.804 / 46.57 | element 5 |
| 10 | -29.5127 | 0.2 | air |  |
| 11 | 1057.3415 | 4.5 | 1.834807 / 42.71 | element 6 |
| 12 | -42.1357 | 0.1 | air |  |
| 13 | -149.4499 | 0.1 | 1.55281 / 37.63 | element 7, asphere |
| 14 | -149.4499 | 4.5 | 1.772499 / 49.6 | element 8 |
| 15 | -56.5247 | 38.507951 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.3336E-06 | 1.3285E-09 | -3.9009E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5078 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.12 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
