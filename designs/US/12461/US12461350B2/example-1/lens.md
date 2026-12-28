# Camera lens, 15 elements, 51.6 mm, f/1.24

- lens: US12461350B2/example-1
- source: US12461350B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.24
- half_field_deg: 22.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 15 elements and 3 aspheric surfaces. The focal length
is 51.6 mm at f/1.24, with a half field of 22.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.605 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1599 | 5.029 | 2.001 / 29.13 | element 1 |
| 2 | 127.5151 | 1.8 | 1.55298 / 55.07 | element 2 |
| 3 | 35.1392 | 14.189 | air |  |
| 4 | -56.1652 | 1.8 | 1.64769 / 33.72 | element 3 |
| 5 | 42.9009 | 9.051 | 1.67769 / 52.63 | element 4 |
| 6 | -921.8234 | 0.5 | air |  |
| 7 | 74.0391 | 9.365 | 1.95375 / 32.32 | element 5 |
| 8 | -92.6044 | 0.5 | air | asphere |
| 9 | 109.3348 | 9.212 | 1.59319 / 67.9 | element 6 |
| 10 | -51.0511 | 1.8 | 1.64769 / 33.72 | element 7 |
| 11 | 61.7478 | 5.999 | air |  |
| 12 | infinity | 12.335 | air | stop |
| 13 | -36.7001 | 1.8 | 1.673 / 38.26 | element 8 |
| 14 | 41.7922 | 10.702 | 1.59319 / 67.9 | element 9 |
| 15 | -62.0087 | 0.5 | air |  |
| 16 | 118.0252 | 5.854 | 1.618 / 63.34 | element 10 |
| 17 | -127.5221 | 0.5 | air |  |
| 18 | 65.5019 | 8.116 | 1.95375 / 32.32 | element 11 |
| 19 | -76.2267 | 0.5 | air | asphere |
| 20 | -316.849 | 4.22 | 1.59319 / 67.9 | element 12 |
| 21 | -69.8142 | 1.8 | 1.6727 / 32.18 | element 13 |
| 22 | 38.0614 | 4.442 | air |  |
| 23 | 137.0773 | 6.948 | 2.001 / 29.13 | element 14 |
| 24 | -54.5598 | 10 | 1.80301 / 25.53 | element 15 |
| 25 | 100 | 17.51231 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.1111E-06 | -1.42339E-10 | -4.30718E-14 | 5.6738E-17 | 0 |
| 19 | 0 | 2.87062E-06 | -1.16915E-09 | 2.36505E-13 | 1.6395E-16 | 0 |
| 25 | 0 | 2.57845E-06 | -1.13034E-10 | 1.28943E-11 | -2.8057E-14 | 3.0303E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.513 | mm | 0.0701 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.605 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
