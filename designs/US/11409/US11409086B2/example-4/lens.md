# Zoom lens, 16 elements, 51.51 to 242.99 mm, f/4.56 to 6.3

- lens: US11409086B2/example-4
- source: US11409086B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.51 to 242.99
- f_number: 4.56 to 6.3
- half_field_deg: 15.9 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 51.51 to 242.99 mm at f/4.56 to 6.3, with a half field
of 15.9 to 3.3 degrees. The table gives 3 positions.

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
| 1 | 51.51 | 4.56 | 15.9 | 13.441 | 35.676 | 2.936 | 36.287 | 12.355 |
| 2 | 85.02 | 5.08 | 9.5 | 37.627 | 23.863 | 6.237 | 27.687 | 21.015 |
| 3 | 242.99 | 6.3 | 3.3 | 74.711 | 2.974 | 2 | 25.101 | 38.805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.0236 | 4.018 | 1.5168 / 64.1 | element 1 |
| 2 | 23725.555 | 0.2 | air |  |
| 3 | 124.2066 | 2.3 | 1.62004 / 36.4 | element 2 |
| 4 | 46.7459 | 6.448 | 1.48749 / 70.3 | element 3 |
| 5 | 2520.5741 | d5 | air |  |
| 6 | -108.3633 | 1.5 | 1.71999 / 50.3 | element 4 |
| 7 | 67.4506 | 1.732 | air |  |
| 8 | -93.8776 | 1.5 | 1.7859 / 44.2 | element 5 |
| 9 | 25.8496 | 2.766 | 1.92286 / 20.9 | element 6 |
| 10 | 95.3882 | d10 | air |  |
| 11 | 356.2133 | 2.426 | 1.8061 / 41 | element 7 |
| 12 | -49.9796 | 0.1 | air |  |
| 13 | 43.5059 | 4.168 | 1.497 / 81.6 | element 8 |
| 14 | -29.1728 | 1.3 | 2.001 / 29.1 | element 9 |
| 15 | -549.6229 | 2 | air |  |
| 16 | infinity | 14.664 | air | stop |
| 17 | 102.2524 | 1.3 | 1.80518 / 25.4 | element 10 |
| 18 | 61.5729 | 1.785 | air |  |
| 19 | -112.5322 | 2.112 | 1.741 / 52.8 | element 11 |
| 20 | -33.221 | 0.1 | air |  |
| 21 | 44.6452 | 2.092 | 1.48749 / 70.3 | element 12 |
| 22 | 3129.207 | d22 | air |  |
| 23 | 36.8126 | 2.689 | 1.79504 / 28.7 | element 13 |
| 24 | -56.4038 | 1.4 | 1.8044 / 39.6 | element 14 |
| 25 | 22.4986 | d25 | air |  |
| 26 | -105.2591 | 3.471 | 1.53172 / 48.8 | element 15 |
| 27 | -25.7255 | 0.1 | air |  |
| 28 | -29.263 | 1.117 | 1.834 / 37.2 | element 16 |
| 29 | -519.0719 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.51 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.355 | mm | 0.0494 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.9 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 85.02 | mm | 0.34 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.015 | mm | 0.0841 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.5 deg, position 2 | 14.5 | mm | 0.29 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 242.99 | mm | 0.972 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.805 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.3 deg, position 3 | 14.5 | mm | 0.29 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
