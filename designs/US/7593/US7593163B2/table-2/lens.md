# Telephoto lens, 11 elements, 149.5 mm, f/2

- lens: US7593163B2/table-2
- source: US7593163B2
- example: Table 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 149.5
- f_number: 2
- half_field_deg: 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Rear converter lens apparatus and taking
system comprising the same". It has 11 elements with spherical surfaces only. The focal length is
149.5 mm at f/2, with a half field of 4.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.889 | 9.12 | 1.48749 / 70.23 | element 1 |
| 2 | -653.223 | 0.2 | air |  |
| 3 | 86.709 | 10.53 | 1.497 / 81.54 | element 2 |
| 4 | 672.762 | 3.06 | air |  |
| 5 | -372.773 | 4.46 | 1.78472 / 25.68 | element 3 |
| 6 | 115.609 | 7.86 | air |  |
| 7 | 103.086 | 11.7 | 1.43875 / 94.93 | element 4 |
| 8 | -247.813 | 1 | air |  |
| 9 | 89.628 | 12.3 | 1.78472 / 25.68 | element 5 |
| 10 | -137.907 | 3.85 | 1.744 / 44.78 | element 6 |
| 11 | 80.187 | 29.7593 | air |  |
| 12 | 36.976 | 9 | 1.6228 / 57.05 | element 7 |
| 13 | 548.969 | 5.19 | 1.71736 / 29.52 | element 8 |
| 14 | 30.722 | 3.1 | air |  |
| 15 | 55.913 | 4.4 | 1.80518 / 25.42 | element 9 |
| 16 | 148.254 | 3.6 | air |  |
| 17 | infinity | 2.5 | air | stop |
| 18 | -672.762 | 2.6 | 1.60342 / 38.03 | element 10 |
| 19 | 38.839 | 7.3 | air |  |
| 20 | 104.607 | 4.2 | 1.788 / 47.37 | element 11 |
| 21 | -301.318 | 44.5951 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 149.5 | mm | 0.598 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 44.5951 | mm | 0.178 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.4 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
