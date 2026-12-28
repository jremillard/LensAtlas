# Zoom lens, 16 elements, 51.41 to 242.92 mm, f/4.64 to 6.17

- lens: US11409086B2/example-5
- source: US11409086B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.41 to 242.92
- f_number: 4.64 to 6.17
- half_field_deg: 16.1 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 51.41 to 242.92 mm at f/4.64 to 6.17, with a half field
of 16.1 to 3.3 degrees. The table gives 3 positions.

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
| 1 | 51.41 | 4.64 | 16.1 | 11.8 | 39.007 | 6.543 | 30.077 | 16.655 |
| 2 | 86.25 | 5.14 | 9.4 | 35.13 | 24.446 | 9.225 | 23.599 | 25.663 |
| 3 | 242.92 | 6.17 | 3.3 | 72.602 | 3 | 3 | 25.088 | 43.155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.5111 | 3.9 | 1.5168 / 64.1 | element 1 |
| 2 | -6223.1448 | 0.1 | air |  |
| 3 | 121.4213 | 2.3 | 1.60342 / 38 | element 2 |
| 4 | 42.3807 | 6.292 | 1.48749 / 70.3 | element 3 |
| 5 | 500.0001 | d5 | air |  |
| 6 | 6605.0198 | 0.98 | 1.7725 / 49.6 | element 4 |
| 7 | 45.1006 | 2.29 | air |  |
| 8 | -41.1183 | 1.2 | 1.7859 / 44.2 | element 5 |
| 9 | 62.1066 | 2.079 | 1.94595 / 18 | element 6 |
| 10 | -284.9 | d10 | air |  |
| 11 | 90.4966 | 4.093 | 1.497 / 81.6 | element 7 |
| 12 | -25.5774 | 1.3 | 1.85026 / 32.4 | element 8 |
| 13 | -63.8809 | 0.1 | air |  |
| 14 | 33.0967 | 2.552 | 1.5168 / 64.1 | element 9 |
| 15 | 190.9028 | 2 | air |  |
| 16 | infinity | 13.262 | air | stop |
| 17 | 81 | 1.3 | 1.71736 / 29.6 | element 10 |
| 18 | 28.8513 | 1.055 | air |  |
| 19 | 90 | 2.05 | 1.71999 / 50.3 | element 11 |
| 20 | -84.724 | 0.1 | air |  |
| 21 | 30.6025 | 2 | 1.71999 / 50.3 | element 12 |
| 22 | 101.0101 | d22 | air |  |
| 23 | 40.743 | 2.8 | 1.79504 / 28.7 | element 13 |
| 24 | -34.7191 | 1.3 | 1.8044 / 39.6 | element 14 |
| 25 | 22.0813 | d25 | air |  |
| 26 | -38.895 | 3.054 | 1.61272 / 58.5 | element 15 |
| 27 | -21.0897 | 0.1 | air |  |
| 28 | -25.0054 | 1.25 | 1.91082 / 35.2 | element 16 |
| 29 | -52.2528 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.41 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.655 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.1 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 86.25 | mm | 0.345 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.663 | mm | 0.103 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.4 deg, position 2 | 14.5 | mm | 0.29 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 242.92 | mm | 0.972 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.155 | mm | 0.173 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.3 deg, position 3 | 14.5 | mm | 0.29 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
