# Camera lens, 7 elements, 1 mm, f/2.87

- lens: US10481370B2/example-1
- source: US10481370B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.87
- half_field_deg: 38.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing the optical system". It has 7 elements and one aspheric surface. The focal length
is 1 mm at f/2.87, with a half field of 38.66 degrees.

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
| 1 | 8.9738 | 0.0649 | 1.51823 / 58.82 | element 1 |
| 2 | 0.4819 | 0.2865 | air |  |
| 3 | 0.7445 | 0.1189 | 1.72916 / 54.61 | element 2 |
| 4 | 1.6219 | 0.0676 | air |  |
| 5 | 1.0084 | 0.1568 | 1.816 / 46.59 | element 3 |
| 6 | -0.7623 | 0.0757 | 1.60342 / 38.03 | element 4 |
| 7 | 8.5872 | 0.0703 | air |  |
| 8 | infinity | 0.127 | air | stop |
| 9 | -0.6482 | 0.0432 | 1.80809 / 22.74 | element 5 |
| 10 | -11.281 | 0.0108 | air |  |
| 11 | -3.7444 | 0.1135 | 1.816 / 46.59 | element 6 |
| 12 | -0.7338 | 0.0054 | air |  |
| 13 | -1.6423 | 0.0757 | 1.80139 / 45.46 | element 7 |
| 14 | -1.0658 | 0.8 | air | asphere |
| 15 | infinity | 0.0508 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.0703 | air |  |
| 17 | infinity | 0.0378 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.0763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 14 | 0 | 7.29513E-01 | 3.24822E+00 | 3.1024E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.005 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.66 deg | 0.78 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
