# Zoom lens, 17 elements, 72.1 to 292 mm, f/4.54 to 5.88

- lens: US10761304B2/example-2
- source: US10761304B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.54 to 5.88
- half_field_deg: 16.79 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements with spherical surfaces only. The
focal length is 72.1 to 292 mm at f/4.54 to 5.88, with a half field of 16.79 to 4.14 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.54 | 16.79 | 2 | 43.552 | 21.465 | 2 | 38.314222 |
| 2 | 100 | 4.76 | 11.99 | 25.989 | 33.897 | 19.956 | 3.509 | 41.609346 |
| 3 | 292 | 5.88 | 4.14 | 75.552 | 2 | 21.465 | 2 | 61.313632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 524.308 | 3.649 | 1.48749 / 70.31 | element 1 |
| 2 | -473.1509 | 0.2 | air |  |
| 3 | 99.8647 | 1.7 | 1.6727 / 32.19 | element 2 |
| 4 | 65.5021 | 8.68 | 1.497 / 81.73 | element 3 |
| 5 | 1712.5853 | d5 | air |  |
| 6 | 93.517 | 1 | 1.834 / 37.18 | element 4 |
| 7 | 34.3474 | 6.92 | air |  |
| 8 | -111.6255 | 1 | 1.603 / 65.44 | element 5 |
| 9 | -404.2382 | 0.2 | air |  |
| 10 | 45.6203 | 2.882 | 1.84666 / 23.8 | element 6 |
| 11 | 103.299 | 3.776 | air |  |
| 12 | -66.2945 | 1 | 1.7 / 48.11 | element 7 |
| 13 | 38.432 | 3.453 | 1.79504 / 28.69 | element 8 |
| 14 | 151.5709 | d14 | air |  |
| 15 | 101.1563 | 3.699 | 1.804 / 46.6 | element 9 |
| 16 | -81.9293 | 0.2 | air |  |
| 17 | 39.5595 | 5.119 | 1.497 / 81.73 | element 10 |
| 18 | -67.2517 | 1 | 1.85026 / 32.35 | element 11 |
| 19 | 148.7139 | 1.531 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 99.636 | 4.438 | 1.5168 / 63.88 | element 12 |
| 22 | -28.3755 | 1 | 1.8061 / 40.97 | element 13 |
| 23 | -55.9883 | d23 | air |  |
| 24 | -69.2441 | 1 | 1.90366 / 31.27 | element 14 |
| 25 | 64.7455 | 7.965 | air |  |
| 26 | 1599.2908 | 4.469 | 1.6727 / 32.19 | element 15 |
| 27 | -30.6814 | 16.326 | air |  |
| 28 | -23.5416 | 1 | 1.804 / 46.6 | element 16 |
| 29 | -175.4914 | 0.343 | air |  |
| 30 | 82.8193 | 3.436 | 1.6727 / 32.19 | element 17 |
| 31 | -167.6215 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.32 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.79 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.61 | mm | 0.166 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.99 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.32 | mm | 0.245 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.14 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
