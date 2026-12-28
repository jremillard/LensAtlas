# Camera lens, 7 elements, 1 mm, f/2.88

- lens: US10481370B2/example-2
- source: US10481370B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.88
- half_field_deg: 38.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing the optical system". It has 7 elements and one aspheric surface. The focal length
is 1 mm at f/2.88, with a half field of 38.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9066 | 0.0649 | 1.51823 / 58.82 | element 1 |
| 2 | 0.462 | 0.2947 | air |  |
| 3 | 0.7074 | 0.1433 | 1.6968 / 55.52 | element 2 |
| 4 | 2.5953 | 0.0135 | air |  |
| 5 | 1.3629 | 0.1541 | 1.816 / 46.59 | element 3 |
| 6 | -0.7481 | 0.0433 | 1.57501 / 41.51 | element 4 |
| 7 | 2.1228 | 0.0973 | air |  |
| 8 | infinity | 0.119 | air | stop |
| 9 | -0.7083 | 0.0433 | 1.72825 / 28.38 | element 5 |
| 10 | 0.9639 | 0.1244 | 1.816 / 46.59 | element 6 |
| 11 | -1.2224 | 0.0108 | air |  |
| 12 | -2.0546 | 0.1081 | 1.77377 / 47.18 | element 7 |
| 13 | -0.8955 | 0.8 | air | asphere |
| 14 | infinity | 0.0508 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.0703 | air |  |
| 16 | infinity | 0.0378 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.0822 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 8.04902E-01 | 2.78398E+00 | 5.02025E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.011 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.66 deg | 0.78 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
