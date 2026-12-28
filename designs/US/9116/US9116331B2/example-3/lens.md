# Zoom lens, 17 elements, 46.883 to 59.383 mm, f/3.4

- lens: US9116331B2/example-3
- source: US9116331B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.883 to 59.383
- f_number: 3.4
- half_field_deg: 21.75 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA ADVANCED LAYERS, INC. from the patent "Projection lens system having
variable magnification". It has 17 elements with spherical surfaces only. The focal length is 46.883
to 59.383 mm at f/3.4, with a half field of 21.75 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 46.883 | 3.401 | 21.747 | 82.66 | 4.867 | 18.491 | 6.078 |
| 2 | 52.398 | 3.401 | 19.587 | 63.366 | 31.816 | 11.709 | 5.203 |
| 3 | 59.383 | 3.4 | 17.404 | 46.047 | 59.206 | 3 | 3.842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.089 | 15.08 | 1.5168 / 64.2 | element 1 |
| 2 | -1431.688 | 0.3 | air |  |
| 3 | 364.361 | 7 | 1.497 / 81.61 | element 2 |
| 4 | 84.916 | 17.323 | air |  |
| 5 | 7065.621 | 4 | 1.497 / 81.61 | element 3 |
| 6 | 102.495 | 30.145 | air |  |
| 7 | -63.773 | 4 | 1.60342 / 38 | element 4 |
| 8 | -2465.28 | 4.586 | air |  |
| 9 | -419.103 | 21.389 | 1.7725 / 49.65 | element 5 |
| 10 | -79.834 | 78.89 | air |  |
| 11 | 73.002 | 6.215 | 1.6727 / 32.17 | element 6 |
| 12 | 91.356 | d12 | air |  |
| 13 | -267.158 | 5 | 1.56883 / 56.04 | element 7 |
| 14 | 58.887 | 2.127 | air |  |
| 15 | 61.435 | 15.291 | 1.497 / 81.61 | element 8 |
| 16 | -177.434 | 0.3 | air |  |
| 17 | 171.807 | 6.242 | 1.497 / 81.61 | element 9 |
| 18 | -1449.492 | d18 | air |  |
| 19 | -84.999 | 2 | 1.497 / 81.61 | element 10 |
| 20 | 254.677 | d20 | air |  |
| 21 | 64.19 | 4.141 | 1.6727 / 32.17 | element 11 |
| 22 | 136.102 | d22 | air |  |
| 23 | infinity | 55.516 | air | stop |
| 24 | -43.506 | 2 | 1.8061 / 40.73 | element 12 |
| 25 | 1572.517 | 2.755 | air |  |
| 26 | -563.456 | 9.647 | 1.497 / 81.61 | element 13 |
| 27 | -53.028 | 0.3 | air |  |
| 28 | 227.199 | 10.782 | 1.497 / 81.61 | element 14 |
| 29 | -85.466 | 0.3 | air |  |
| 30 | 154.117 | 3 | 1.7433 / 49.23 | element 15 |
| 31 | 96.417 | 4.16 | air |  |
| 32 | 164.074 | 8.668 | 1.497 / 81.61 | element 16 |
| 33 | -204.947 | 0.583 | air |  |
| 34 | 109.777 | 8.035 | 1.497 / 81.61 | element 17 |
| 35 | -2799.915 | 23.129 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.2 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.45 |  |
| 39 | infinity | 0.5 | air |  |
| 40 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.883 | mm | 0.188 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 107.478 | mm | 0.43 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 21.747 deg, position 1 | 18.71 | mm | 0.374 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 52.398 | mm | 0.21 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 107.469 | mm | 0.43 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.587 deg, position 2 | 18.71 | mm | 0.374 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 59.383 | mm | 0.238 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 107.472 | mm | 0.43 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.404 deg, position 3 | 18.71 | mm | 0.374 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
