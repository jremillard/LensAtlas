# Zoom lens, 8 elements, 38.819 to 144.764 mm, f/5.24 to 13.81

- lens: US7006302B2/example-10
- source: US7006302B2
- example: Example 10, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.819 to 144.764
- f_number: 5.24 to 13.81
- half_field_deg: 28.36 to 8.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 38.819 to 144.764 mm
at f/5.24 to 13.81, with a half field of 28.36 to 8.35 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.819 | 5.24 | 28.355 | 5.48 | 10.13 | 8 |
| 2 | 75.502 | 8.4 | 15.49 | 13.55 | 5 | 23.86 |
| 3 | 144.764 | 13.81 | 8.354 | 18.8 | 1.5 | 52.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.318 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -32.261 | 0.2 | air |  |
| 3 | 21.713 | 3.2 | 1.497 / 81.54 | element 2 |
| 4 | -131.492 | d4 | air |  |
| 5 | infinity | 1.36 | air | stop |
| 6 | -25.441 | 1 | 1.84666 / 23.78 | element 3 |
| 7 | -154.058 | 0.51 | air |  |
| 8 | 27.918 | 3.39 | 1.62004 / 36.26 | element 4 |
| 9 | -6.422 | 1 | 1.788 / 47.37 | element 5 |
| 10 | 41.155 | 0.42 | air |  |
| 11 | 27.95 | 3.61 | 1.58213 / 59.28 | element 6, asphere |
| 12 | -10.269 | d12 | air | asphere |
| 13 | -66.821 | 3.13 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -116.419 | 2.78 | air | asphere |
| 15 | -11.002 | 1.5 | 1.7725 / 49.6 | element 8 |
| 16 | -664.086 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.1091E-05 | 5.3591E-06 | -1.0381E-07 | 4.9115E-09 |
| 12 | 0 | 6.6667E-05 | 4.7157E-06 | -1.6682E-07 | 6.6164E-09 |
| 13 | 0 | -1.6119E-05 | -3.0057E-06 | 4.696E-08 | -2.1369E-10 |
| 14 | 0 | -1.3999E-04 | -3.6689E-06 | 4.4601E-08 | -2.5354E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.819 | mm | 0.155 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.355 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 75.502 | mm | 0.302 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.49 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 144.764 | mm | 0.579 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.354 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
