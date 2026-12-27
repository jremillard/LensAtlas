# Camera lens, 7 elements, 1 mm, f/2.07

- lens: US9671586B2/example-3
- source: US9671586B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.07
- half_field_deg: 32.97
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 7 elements and 3 aspheric surfaces. The focal length is 1
mm at f/2.07, with a half field of 32.97 degrees.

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
- Half field: 32.97 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4622 | 0.0435 | 1.58913 / 61.18 | element 1, asphere |
| 2 | 0.516 | 0.5357 | air | asphere |
| 3 | 0.8814 | 0.1957 | 1.7725 / 49.6 | element 2 |
| 4 | -4.0282 | 0.0043 | air |  |
| 5 | 1.1956 | 0.0696 | 1.8081 / 22.76 | element 3 |
| 6 | 1.0179 | 0.1913 | air |  |
| 7 | infinity | 0.2913 | air | stop |
| 8 | -0.5339 | 0.0348 | 1.84666 / 23.8 | element 4 |
| 9 | -38.5119 | 0.1348 | 1.83481 / 42.73 | element 5 |
| 10 | -0.7044 | 0.0043 | air |  |
| 11 | -3.0029 | 0.087 | 1.83481 / 42.73 | element 6, asphere |
| 12 | -1.1129 | 0.39689 | air |  |
| 13 | 3.4782 | 0.087 | 1.7545 / 52.32 | element 7 |
| 14 | 86.9562 | 0.69734 | air |  |
| 15 | infinity | 0.0691 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.0435 | air |  |
| 17 | infinity | 0.0304 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.03033 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A12 |
|---|---|---|---|---|
| 1 | -1.0919 | -6.9279E-02 | 0 | 0 |
| 2 | -0.5445 | 1.51191E-01 | 3.57304E-01 | 0 |
| 11 | -6.9869 | -3.53602E-01 | 0 | 3.9689E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.97 deg | 0.63 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
