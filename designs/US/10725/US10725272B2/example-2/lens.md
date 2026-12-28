# Zoom lens, 13 elements, 71.4 to 294 mm, f/4.7 to 6.44

- lens: US10725272B2/example-2
- source: US10725272B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.7 to 6.44
- half_field_deg: 11.42 to 2.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 13 elements with spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.7 to 6.44,
with a half field of 11.42 to 2.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.7 | 11.42 | 3 | 29.124 | 9.294 | 38.523827 |
| 2 | 105 | 4.74 | 7.65 | 27.419 | 23.882 | 10.871 | 39.122539 |
| 3 | 294 | 6.44 | 2.73 | 53.254 | 2 | 15.165 | 64.520435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.0136 | 6.369 | 1.5168 / 63.88 | element 1 |
| 2 | -569.5201 | 0.287 | air |  |
| 3 | 111.7962 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 36.8295 | 8.708 | 1.5168 / 63.88 | element 3 |
| 5 | 239.6437 | d5 | air |  |
| 6 | -196.3998 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 17.825 | 4.472 | 1.80518 / 25.45 | element 5 |
| 8 | 63.8758 | 2.22 | air |  |
| 9 | -50.155 | 1 | 1.801 / 34.92 | element 6 |
| 10 | 107.3132 | d10 | air |  |
| 11 | 98.4276 | 3.799 | 1.5168 / 63.88 | element 7 |
| 12 | -44.7987 | d12 | air |  |
| 13 | 33.5689 | 5.221 | 1.48749 / 70.31 | element 8 |
| 14 | -34.6171 | 1 | 1.7552 / 27.57 | element 9 |
| 15 | -464.1612 | 1.88 | air |  |
| 16 | infinity | 31.253 | air | stop |
| 17 | -215.7008 | 3.558 | 1.8061 / 40.97 | element 10 |
| 18 | -18.9067 | 1 | 1.6968 / 55.52 | element 11 |
| 19 | 29.6933 | 2 | air |  |
| 20 | 25.4517 | 4.902 | 1.51742 / 52.2 | element 12 |
| 21 | -34.1288 | 6.212 | air |  |
| 22 | -19.1689 | 1 | 1.7725 / 49.62 | element 13 |
| 23 | -46.3649 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.42 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.12 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.52 | mm | 0.258 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
