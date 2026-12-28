# Zoom lens, 20 elements, 103 to 420 mm, f/4.6 to 7.2

- lens: US11243385B2/example-3
- source: US11243385B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 420
- f_number: 4.6 to 7.2
- half_field_deg: 11.86 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 20 elements with spherical surfaces only. The focal length is 103 to 420 mm at
f/4.6 to 7.2, with a half field of 11.86 to 2.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d25 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.86 | 13.7 | 26.57 | 13.53 | 23.32 | 20.76 | 19.73 | 18.6 |
| 2 | 200 | 5.2 | 6.17 | 68.29 | 19.68 | 18.59 | 18.27 | 12.22 | 21.94 | 32.31 |
| 3 | 420 | 7.2 | 2.95 | 98.51 | 2.49 | 24.22 | 12.63 | 1.5 | 27.34 | 59.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.436 | 6.5 | 1.497 / 81.54 | element 1 |
| 2 | 2367.137 | 0.2 | air |  |
| 3 | 152.737 | 2.7 | 1.6134 / 44.27 | element 2 |
| 4 | 71.935 | 9.4 | 1.43875 / 94.66 | element 3 |
| 5 | 1232.271 | d5 | air |  |
| 6 | 809.007 | 1.5 | 1.6968 / 55.53 | element 4 |
| 7 | 62.205 | 3.7 | air |  |
| 8 | -58.277 | 1.5 | 1.497 / 81.54 | element 5 |
| 9 | 78.375 | 2.8 | 1.76182 / 26.52 | element 6 |
| 10 | 685.735 | d10 | air |  |
| 11 | 49.577 | 6 | 1.497 / 81.54 | element 7 |
| 12 | -72.478 | 0.2 | air |  |
| 13 | 62.006 | 6 | 1.5927 / 35.31 | element 8 |
| 14 | -55.369 | 1.5 | 1.95375 / 32.32 | element 9 |
| 15 | 113.703 | 5 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -35.535 | 1.1 | 1.43875 / 94.93 | element 10 |
| 18 | -149.322 | d18 | air |  |
| 19 | -504.865 | 3.5 | 1.69895 / 30.13 | element 11 |
| 20 | -39.275 | 0.2 | air |  |
| 21 | 144.914 | 5.2 | 1.51742 / 52.43 | element 12 |
| 22 | -32.976 | 1.1 | 2.0509 / 26.94 | element 13 |
| 23 | -281.312 | 0.2 | air |  |
| 24 | 51.291 | 3.5 | 1.497 / 81.54 | element 14 |
| 25 | -180.611 | d25 | air |  |
| 26 | 63.009 | 3.2 | 1.64769 / 33.79 | element 15 |
| 27 | -154.556 | 1.2 | 1.7725 / 49.6 | element 16 |
| 28 | 36.508 | d28 | air |  |
| 29 | 123.984 | 4 | 1.48749 / 70.23 | element 17 |
| 30 | -67.413 | 2.07 | air |  |
| 31 | -93.888 | 1.4 | 1.59282 / 68.63 | element 18 |
| 32 | 81.759 | 3.81 | air |  |
| 33 | -48.665 | 1.4 | 1.497 / 81.54 | element 19 |
| 34 | 45.429 | 4.2 | 1.72047 / 34.71 | element 20 |
| 35 | 309.933 | d35 | air |  |
| 36 | infinity | 1 | 1.51633 / 64.14 |  |
| 37 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.26 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 33.96 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 420 | mm | 1.68 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 61.19 | mm | 0.245 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.95 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
