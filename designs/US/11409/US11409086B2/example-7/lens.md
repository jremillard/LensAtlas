# Zoom lens, 16 elements, 51.25 to 244.5 mm, f/4.64 to 6.42

- lens: US11409086B2/example-7
- source: US11409086B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.25 to 244.5
- f_number: 4.64 to 6.42
- half_field_deg: 16.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 51.25 to 244.5 mm at f/4.64 to 6.42, with a half field
of 16.3 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.25 | 4.64 | 16.3 | 11.4 | 39.608 | 3 | 27.581 | 17.052 |
| 2 | 86.18 | 5.26 | 9.4 | 36.275 | 23.775 | 7.122 | 23.8 | 20.583 |
| 3 | 244.5 | 6.42 | 3.3 | 71.915 | 3 | 3.754 | 25.132 | 40.472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.46664 | 4.09 | 1.5168 / 64.1 | element 1 |
| 2 | -1965.9773 | 0.1 | air |  |
| 3 | 130.30808 | 2.3 | 1.60342 / 38 | element 2 |
| 4 | 43.48647 | 6.3 | 1.48749 / 70.3 | element 3 |
| 5 | 450 | d5 | air |  |
| 6 | 268.80354 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 44.43348 | 2.59 | air |  |
| 8 | -37.26227 | 1.2 | 1.8061 / 41 | element 5 |
| 9 | 52.7428 | 2.22 | 1.94595 / 18 | element 6 |
| 10 | -328.24497 | d10 | air |  |
| 11 | 49.7908 | 4.69 | 1.497 / 81.6 | element 7 |
| 12 | -28.1755 | 1.25 | 1.90366 / 31.3 | element 8 |
| 13 | -81.07604 | 0.1 | air |  |
| 14 | 35.34536 | 2.53 | 1.56883 / 56 | element 9 |
| 15 | -578.67604 | 2 | air |  |
| 16 | infinity | 12.554 | air | stop |
| 17 | 44.40415 | 1.65 | 1.902 / 25.3 | element 10 |
| 18 | 21.10839 | 0.955 | air |  |
| 19 | 85 | 2.21 | 1.744 / 44.8 | element 11 |
| 20 | -85.0001 | 0.1 | air |  |
| 21 | 19.81161 | 2.36 | 1.744 / 44.8 | element 12 |
| 22 | 33.30793 | d22 | air |  |
| 23 | 38.31794 | 2.49 | 1.80518 / 25.4 | element 13 |
| 24 | -34.14118 | 1.25 | 1.8044 / 39.6 | element 14 |
| 25 | 20.46917 | d25 | air |  |
| 26 | -37.68147 | 3.32 | 1.56384 / 60.7 | element 15 |
| 27 | -19.16939 | 0.32 | air |  |
| 28 | -23.26939 | 1.25 | 1.91082 / 35.2 | element 16 |
| 29 | -48.50735 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.25 | mm | 0.205 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.052 | mm | 0.0682 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.3 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 86.18 | mm | 0.345 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.583 | mm | 0.0823 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.4 deg, position 2 | 14.5 | mm | 0.29 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 244.5 | mm | 0.978 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.472 | mm | 0.162 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.3 deg, position 3 | 14.5 | mm | 0.29 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
