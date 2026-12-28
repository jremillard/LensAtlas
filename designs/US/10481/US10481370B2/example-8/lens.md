# Camera lens, 7 elements, 1 mm, f/2.88

- lens: US10481370B2/example-8
- source: US10481370B2
- example: Example 8, TABLE-US-00008 in text.md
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
| 1 | 1.9223 | 0.0632 | 1.57957 / 53.74 | element 1 |
| 2 | 0.5749 | 0.3992 | air |  |
| 3 | 0.5513 | 0.1062 | 1.7725 / 49.62 | element 2 |
| 4 | 1.0806 | 0.1583 | air |  |
| 5 | infinity | 0.0928 | air | stop |
| 6 | 0.7481 | 0.1367 | 1.883 / 40.66 | element 3 |
| 7 | -0.7562 | 0.0316 | 1.69895 / 30.13 | element 4 |
| 8 | 0.9931 | 0.0974 | air |  |
| 9 | -0.5135 | 0.0368 | 1.69895 / 30.13 | element 5 |
| 10 | 3.0398 | 0.0635 | 1.755 / 52.33 | element 6 |
| 11 | -7.5617 | 0.0105 | air |  |
| 12 | 3.3409 | 0.1196 | 1.7905 / 45.01 | element 7 |
| 13 | -0.8993 | 0.675 | air | asphere |
| 14 | infinity | 0.0963 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.0774 | air |  |
| 16 | infinity | 0.0368 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.038 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.3016E+00 | 3.4411E+00 | 2.7592E+00 | -4.1017E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.853 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.87 deg | 0.79 | mm | 0.0158 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.877257): printed BF 0.853 (which matches TL 2.169) disagrees
  with the table's own back spaces, which give 0.878 with plates in air.
