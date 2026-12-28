# Wide-angle lens, 7 elements, 2.15 mm, f/2.3

- lens: US9323031B2/example-5
- source: US9323031B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2.3
- half_field_deg: 53.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.15 mm at f/2.3, with a half field of
53.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.0243 | 1.07 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 3.716 | 1.34 | air | asphere |
| 3 | 9.0069 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 2.4739 | 1.09 | air |  |
| 5 | 18.5848 | 2.41 | 1.92286 / 18.9 | element 3 |
| 6 | -18.5848 | 0.86 | air |  |
| 7 | 6.399 | 1.11 | 1.92286 / 18.9 | element 4 |
| 8 | 3.2922 | 0.11 | air |  |
| 9 | 4 | 2.69 | 1.67003 / 47.23 | element 5 |
| 10 | -4 | 0.14 | air |  |
| 11 | infinity | 1.48 | air | stop |
| 12 | 5.1132 | 2.33 | 1.497 / 81.54 | element 6 |
| 13 | -5.1132 | 0.14 | air |  |
| 14 | -3.748 | 0.94 | 1.92286 / 18.9 | element 7 |
| 15 | -7.0196 | 0.5 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.395734E-03 | -1.069373E-04 | 1.248318E-06 | 3.313107E-09 |
| 2 | 0 | 4.68493E-03 | 2.226284E-04 | 5.818162E-05 | -7.383476E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.58 | mm | 0.0103 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
