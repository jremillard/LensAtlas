# Camera lens, 6 elements, 1 mm, f/2.88

- lens: US10481370B2/example-3
- source: US10481370B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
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
for manufacturing the optical system". It has 6 elements and one aspheric surface. The focal length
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
| 1 | 9.7931 | 0.0541 | 1.58913 / 61.22 | element 1 |
| 2 | 0.5154 | 0.2811 | air |  |
| 3 | 0.5453 | 0.1514 | 1.72916 / 54.61 | element 2 |
| 4 | 1.7533 | 0.0432 | air |  |
| 5 | 1.0662 | 0.1703 | 1.816 / 46.59 | element 3 |
| 6 | -1.1441 | 0.0432 | 1.69895 / 30.13 | element 4 |
| 7 | 5.1348 | 0.073 | air |  |
| 8 | infinity | 0.0757 | air | stop |
| 9 | -0.5394 | 0.0432 | 1.72825 / 28.38 | element 5 |
| 10 | 1.1332 | 0.1622 | 1.85135 / 40.1 | element 6 |
| 11 | -0.7326 | 0.8 | air | asphere |
| 12 | infinity | 0.0508 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.0703 | air |  |
| 14 | infinity | 0.0378 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.0352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 11 | 0 | 1.50488E+00 | 6.65086E-01 | -5.28484E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.964 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.66 deg | 0.78 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
