# Camera lens, 8 elements, 36.01 mm, f/1.85

- lens: US8896941B2/table-1
- source: US8896941B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.01
- f_number: 1.85
- half_field_deg: 21.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Image capturing lens, optical apparatus having
same, and method for manufacturing image-capturing lens". It has 8 elements and one aspheric
surface. The focal length is 36.01 mm at f/1.85, with a half field of 21.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.885 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.7002 | 1.4 | 1.58913 / 61.18 | element 1 |
| 2 | 25.8526 | 9.59 | air |  |
| 3 | 29.7335 | 5.09 | 1.7725 / 49.61 | element 2 |
| 4 | -801.6732 | 0.1 | air |  |
| 5 | 20.3542 | 4.65 | 1.834 / 37.17 | element 3 |
| 6 | 15.3218 | 5.97 | air |  |
| 7 | infinity | 11.2452 | air | stop |
| 8 | -15.0395 | 1.5 | 1.84666 / 23.78 | element 4 |
| 9 | -662.9579 | 4.5 | 1.804 / 46.58 | element 5 |
| 10 | -27.5128 | 0.69 | air |  |
| 11 | -100 | 0.05 | 1.55389 / 38.09 | element 6, asphere |
| 12 | -100 | 4.39 | 1.804 / 46.58 | element 7 |
| 13 | -29.228 | 0.1 | air |  |
| 14 | -289.2477 | 3.73 | 1.804 / 46.58 | element 8 |
| 15 | -38.0644 | 37 | air |  |
| 16 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -8.7071E-06 | 5.0224E-09 | -4.5994E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.01 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.885 deg | 14.1 | mm | 0.282 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
