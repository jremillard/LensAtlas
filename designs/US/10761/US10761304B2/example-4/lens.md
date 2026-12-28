# Zoom lens, 16 elements, 72.1 to 292 mm, f/4.58 to 5.88

- lens: US10761304B2/example-4
- source: US10761304B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.58 to 5.88
- half_field_deg: 16.76 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 72.1 to 292 mm at f/4.58 to 5.88, with a half field of 16.76 to 4.14 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.58 | 16.76 | 2 | 41.838 | 24.804 | 2 | 38.319517 |
| 2 | 100 | 4.77 | 11.96 | 25.714 | 32.72 | 23.298 | 3.505 | 41.323103 |
| 3 | 292 | 5.88 | 4.14 | 72.838 | 2 | 24.804 | 2 | 62.319627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 397.7403 | 3.807 | 1.48749 / 70.31 | element 1 |
| 2 | -541.2704 | 0.2 | air |  |
| 3 | 98.5962 | 1.7 | 1.6727 / 32.19 | element 2 |
| 4 | 64.4142 | 7.53 | 1.497 / 81.73 | element 3 |
| 5 | 2167.3548 | d5 | air |  |
| 6 | 153.3759 | 1 | 1.8061 / 40.97 | element 4 |
| 7 | 35.8256 | 8.557 | air |  |
| 8 | 37.5306 | 2.567 | 1.84666 / 23.8 | element 5 |
| 9 | 55.0899 | 4.528 | air |  |
| 10 | -64.5906 | 1 | 1.7 / 48.11 | element 6 |
| 11 | 45.3004 | 3.006 | 1.84666 / 23.8 | element 7 |
| 12 | 146.7719 | d12 | air |  |
| 13 | 120.3729 | 3.847 | 1.79952 / 42.09 | element 8 |
| 14 | -66.6553 | 0.2 | air |  |
| 15 | 40.5542 | 5.444 | 1.497 / 81.73 | element 9 |
| 16 | -51.5427 | 1 | 1.85026 / 32.35 | element 10 |
| 17 | 136.7432 | 1.574 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 73.0072 | 4.267 | 1.5168 / 63.88 | element 11 |
| 20 | -41.6199 | 1.157 | air |  |
| 21 | -36.8096 | 1 | 1.801 / 34.92 | element 12 |
| 22 | -63.5855 | d22 | air |  |
| 23 | 142.7978 | 1 | 1.90366 / 31.27 | element 13 |
| 24 | 39.2858 | 5.972 | air |  |
| 25 | -32.2173 | 2.394 | 1.80518 / 25.45 | element 14 |
| 26 | -25.4336 | 17.643 | air |  |
| 27 | -22.2559 | 1 | 1.7725 / 49.62 | element 15 |
| 28 | -60.4849 | 0.2 | air |  |
| 29 | 133.6379 | 3.767 | 1.69895 / 30.13 | element 16 |
| 30 | -86.4148 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.32 | mm | 0.153 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.76 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.32 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.96 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.32 | mm | 0.249 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.14 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
