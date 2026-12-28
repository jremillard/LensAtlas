# Camera lens, 7 elements, 1 mm, f/2.9

- lens: US10481370B2/example-5
- source: US10481370B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: 38.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing the optical system". It has 7 elements and one aspheric surface. The focal length
is 1 mm at f/2.9, with a half field of 38.89 degrees.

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
- Half field: 38.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6259 | 0.0654 | 1.57957 / 53.74 | element 1 |
| 2 | 0.5493 | 0.3104 | air |  |
| 3 | 0.6062 | 0.1443 | 1.7725 / 49.62 | element 2 |
| 4 | 1.5848 | 0.1253 | air |  |
| 5 | infinity | 0.0599 | air | stop |
| 6 | 0.904 | 0.1361 | 1.883 / 40.66 | element 3 |
| 7 | -0.7166 | 0.049 | 1.69895 / 30.13 | element 4 |
| 8 | 1.5976 | 0.1116 | air |  |
| 9 | -0.5352 | 0.0381 | 1.69895 / 30.13 | element 5 |
| 10 | 2.4515 | 0.1144 | 1.755 / 52.34 | element 6 |
| 11 | -1.3426 | 0.0136 | air |  |
| 12 | -2.5596 | 0.0899 | 1.7905 / 44.98 | element 7 |
| 13 | -0.8727 | 0.7 | air | asphere |
| 14 | infinity | 0.0512 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.0708 | air |  |
| 16 | infinity | 0.0381 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.0812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.01556E+00 | 3.4327E+00 | 7.30966E+00 | -2.79168E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.911 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.89 deg | 0.79 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
