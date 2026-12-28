# Camera lens, 7 elements, 1 mm, f/2.88

- lens: US10481370B2/example-6
- source: US10481370B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.88
- half_field_deg: 38.87
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing the optical system". It has 7 elements and one aspheric surface. The focal length
is 1 mm at f/2.88, with a half field of 38.87 degrees.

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
- Half field: 38.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2298 | 0.0654 | 1.57957 / 53.74 | element 1 |
| 2 | 0.5417 | 0.3105 | air |  |
| 3 | 0.6004 | 0.1416 | 1.7725 / 49.62 | element 2 |
| 4 | 1.5414 | 0.1253 | air |  |
| 5 | infinity | 0.0681 | air | stop |
| 6 | 0.8973 | 0.1471 | 1.883 / 40.66 | element 3 |
| 7 | -0.6787 | 0.0327 | 1.69895 / 30.13 | element 4 |
| 8 | 1.5571 | 0.1144 | air |  |
| 9 | -0.5235 | 0.0381 | 1.69895 / 30.13 | element 5 |
| 10 | 3.3903 | 0.1117 | 1.755 / 52.34 | element 6 |
| 11 | -1.1441 | 0.0109 | air |  |
| 12 | -2.1786 | 0.0871 | 1.7905 / 44.98 | element 7 |
| 13 | -0.8906 | 0.7 | air | asphere |
| 14 | infinity | 0.0512 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.0708 | air |  |
| 16 | infinity | 0.0381 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.0812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.02354E+00 | 3.25403E+00 | 7.94663E+00 | -3.18141E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.911 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.87 deg | 0.79 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
