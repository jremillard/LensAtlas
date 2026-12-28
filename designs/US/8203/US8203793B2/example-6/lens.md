# Zoom lens, 12 elements, 45.21 to 58.6 mm, f/2.5 to 3

- lens: US8203793B2/example-6
- source: US8203793B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.21 to 58.6
- f_number: 2.5 to 3
- half_field_deg: 24.87 to 19.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 45.21 to
58.6 mm at f/2.5 to 3, with a half field of 24.87 to 19.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d17 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.21 | 2.5 | 24.87 | 17.54 | 16.92 | 1.56 | 6.65 | 17.74 |
| 2 | 51.49 | 2.74 | 22.15 | 13.39 | 13.6 | 9.02 | 6.66 | 17.38 |
| 3 | 58.6 | 3 | 19.68 | 10 | 8.5 | 16.79 | 7.38 | 16.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.639 | 7.3 | 1.713 / 53.9 | element 1 |
| 2 | -906.576 | 0.2 | air |  |
| 3 | 67.153 | 2 | 1.48749 / 70.2 | element 2 |
| 4 | 31.37 | 10.25 | air |  |
| 5 | -136.087 | 1.6 | 1.48749 / 70.2 | element 3 |
| 6 | 31.328 | d6 | air |  |
| 7 | 40.004 | 4.25 | 1.84666 / 23.8 | element 4 |
| 8 | 250.89 | d8 | air |  |
| 9 | infinity | 3.5 | air | stop |
| 10 | 91.061 | 7.1 | 1.7725 / 49.6 | element 5 |
| 11 | -26.626 | 0 | air |  |
| 12 | -26.642 | 1.6 | 1.80518 / 25.4 | element 6 |
| 13 | -202.819 | d13 | air |  |
| 14 | 92.046 | 5 | 1.7725 / 49.6 | element 7 |
| 15 | -43.002 | 0.9 | air |  |
| 16 | -32.892 | 1.5 | 1.80518 / 25.4 | element 8 |
| 17 | 51.153 | d17 | air |  |
| 18 | -39.174 | 1.8 | 1.8466 / 23.5 | element 9 |
| 19 | 142.329 | 0 | air |  |
| 20 | 134.628 | 10 | 1.53996 / 59.5 | element 10 |
| 21 | -43.142 | 0.2 | air |  |
| 22 | 32156.517 | 6.1 | 1.84666 / 23.8 | element 11 |
| 23 | -69.892 | 0.2 | air |  |
| 24 | 153.672 | 10.1 | 1.77071 / 23 | element 12 |
| 25 | -120.548 | 5 | air |  |
| 26 | infinity | 39 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.21 | mm | 0.181 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.74 | mm | 0.071 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 51.49 | mm | 0.206 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.38 | mm | 0.0695 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 58.6 | mm | 0.234 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.94 | mm | 0.0678 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
