# Camera lens, 10 elements, 28.824 mm, f/2.91

- lens: US12791842B2/example-2
- source: US12791842B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.824
- f_number: 2.91
- half_field_deg: 38.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 10 elements and 3 aspheric surfaces. The focal length is
28.824 mm at f/2.91, with a half field of 38.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.029 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.65263 | 0.8 | 1.53172 / 48.78 | element 1 |
| 2 | 18.07229 | 1.03 | air |  |
| 3 | 19.61204 | 2.3 | 1.804 / 46.6 | element 2 |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 4.85 | air | stop |
| 6 | 39.03942 | 3 | 2.001 / 29.12 | element 3 |
| 7 | -14.018 | 0.7 | 1.80518 / 25.45 | element 4 |
| 8 | 44.52125 | 3.457 | air |  |
| 9 | -11.08066 | 0.9 | 1.80809 / 22.74 | element 5 |
| 10 | -29.93301 | 0.15 | air |  |
| 11 | infinity | 6.55 | 1.804 / 46.6 | element 6 |
| 12 | -17.50329 | 0.14 | 1.56093 / 36.64 | element 7 |
| 13 | -16.27553 | 4.45 | air | asphere |
| 14 | -26.85154 | 2 | 1.53113 / 55.73 | element 8, asphere |
| 15 | -28.96313 | 0.2 | air | asphere |
| 16 | infinity | 4.5 | 1.804 / 46.6 | element 9 |
| 17 | -36.85132 | 3.7 | air |  |
| 18 | -34.46648 | 1.2 | 1.64769 / 33.73 | element 10 |
| 19 | 173.14403 | 11.223 | air |  |
| 20 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 21 | infinity | 0.859671 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 13 | 0 | 2.85655E-05 | -1.38279E-08 | 5.79289E-10 | 9.06875E-13 | -2.2576E-15 | 1.3307E-17 |
| 14 | 0 | 2.41081E-05 | 9.24872E-08 | -6.64821E-10 | 1.30136E-12 | 8.8976E-16 | 0 |
| 15 | 0 | 3.97489E-05 | 2.41498E-07 | -1.14609E-09 | 2.49848E-12 | -2.3864E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.824 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.86 | mm | 0.0144 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.029 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
