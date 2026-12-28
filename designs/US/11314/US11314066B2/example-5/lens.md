# Wide-angle lens, 16 elements, 22.7 mm, f/2.92

- lens: US11314066B2/example-5
- source: US11314066B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.7
- f_number: 2.92
- half_field_deg: 45.74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NIKON CORPORATION from the patent "Variable magnification optical system,
optical apparatus, and method for producing variable magnification optical system". It has 16
elements and 3 aspheric surfaces. The focal length is 22.7 mm at f/2.92, with a half field of 45.74
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.74 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3049.4158 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 109.934 | 7.861 | 1.816 / 46.59 | element 2 |
| 3 | -1409.8119 | 0.2 | air |  |
| 4 | 101.3915 | 6.059 | 1.816 / 46.59 | element 3 |
| 5 | 503.441 | 2 | air |  |
| 6 | 239.3378 | 1.3 | 1.816 / 46.59 | element 4, asphere |
| 7 | 22.0458 | 9.224 | air |  |
| 8 | -40.1436 | 1.3 | 1.7725 / 49.62 | element 5 |
| 9 | -121.4951 | 0.2 | air |  |
| 10 | -196.1454 | 4.421 | 1.95 / 29.37 | element 6 |
| 11 | -34.6549 | 1.015 | air |  |
| 12 | -29.7495 | 1.3 | 1.59349 / 67 | element 7 |
| 13 | -185.4662 | 35.154 | air |  |
| 14 | infinity | 0.2 | air | stop |
| 15 | 47.068 | 3.025 | 1.883 / 40.66 | element 8 |
| 16 | 271.9137 | 10.13 | air |  |
| 17 | 176.7677 | 2.592 | 1.59319 / 67.9 | element 9 |
| 18 | -179.04 | 0.2 | air |  |
| 19 | 86.4232 | 5.895 | 1.59319 / 67.9 | element 10 |
| 20 | -27.4209 | 1 | 1.95 / 29.37 | element 11 |
| 21 | -41.6214 | 4.461 | air |  |
| 22 | -33.9616 | 1 | 1.72825 / 28.38 | element 12 |
| 23 | 151.3178 | 0.2 | air |  |
| 24 | 84.0645 | 3.506 | 1.71999 / 50.27 | element 13 |
| 25 | -174.4171 | 20.335 | air |  |
| 26 | 140.7071 | 4.753 | 1.54814 / 45.78 | element 14 |
| 27 | -72.5378 | 2.986 | air | asphere |
| 28 | -60.386 | 1.3 | 1.7495 / 35.25 | element 15, asphere |
| 29 | 326.8097 | 1.986 | air |  |
| 30 | 45 | 7.77 | 1.64 / 60.19 | element 16 |
| 31 | 459.8861 | 14.081355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.90328E-07 | -2.96841E-09 | 5.16084E-12 | -3.05458E-15 |
| 27 | 0 | 2.61448E-06 | 8.65353E-09 | -3.00982E-11 | 4.50822E-14 |
| 28 | 0 | -6.11667E-06 | 9.18242E-09 | -3.76607E-11 | 4.75789E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.7 | mm | 0.0908 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.08 | mm | 0.0563 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.74 deg | 19.18 | mm | 0.384 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
