# Zoom lens, 26 elements, 71.4 to 196 mm, f/4.1

- lens: US10578844B2/example-1
- source: US10578844B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 4.1
- half_field_deg: 17 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 26 elements with spherical surfaces
only. The focal length is 71.4 to 196 mm at f/4.1, with a half field of 17 to 6.2 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d17 | d46 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.1 | 17 | 1 | 24.799 | 23.916 | 37.336711 |
| 2 | 140 | 4.1 | 8.7 | 37.026 | 11.69 | 1 | 37.336229 |
| 3 | 196 | 4.1 | 6.2 | 47.716 | 1 | 1 | 37.337447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.536 | 1.2 | 1.76182 / 26.58 | element 1 |
| 2 | 64.499 | 9.366 | 1.49782 / 82.57 | element 2 |
| 3 | 492.821 | 0.1 | air |  |
| 4 | 75.862 | 6.55 | 1.49782 / 82.57 | element 3 |
| 5 | 264.546 | d5 | air |  |
| 6 | 126.389 | 4.319 | 1.84666 / 23.8 | element 4 |
| 7 | -94.375 | 1.2 | 1.61772 / 49.81 | element 5 |
| 8 | 25.634 | 3.792 | air |  |
| 9 | 231.776 | 1.2 | 1.90265 / 35.72 | element 6 |
| 10 | 46.195 | 4.729 | air |  |
| 11 | 39.709 | 3.269 | 1.80518 / 25.45 | element 7 |
| 12 | 159.426 | 2.773 | air |  |
| 13 | -37.627 | 1.2 | 1.883 / 40.66 | element 8 |
| 14 | -110.363 | d14 | air |  |
| 15 | 1669.225 | 5.089 | 1.816 / 46.59 | element 9 |
| 16 | -27.674 | 1.2 | 1.95 / 29.37 | element 10 |
| 17 | -57.219 | d17 | air |  |
| 18 | infinity | 0.1 | air | stop |
| 19 | 128.237 | 3.498 | 1.883 / 40.66 | element 11 |
| 20 | -84.529 | 0.2 | air |  |
| 21 | 38.419 | 5.579 | 1.5186 / 69.89 | element 12 |
| 22 | -52.514 | 1.2 | 1.902 / 25.26 | element 13 |
| 23 | 574.136 | 1.77 | air |  |
| 24 | -100.148 | 1.2 | 1.90265 / 35.72 | element 14 |
| 25 | 38.967 | 2.586 | air |  |
| 26 | -70.46 | 1.2 | 1.7495 / 35.25 | element 15 |
| 27 | 23.945 | 5.99 | 1.80518 / 25.45 | element 16 |
| 28 | -51.89 | 21.537 | air |  |
| 29 | 33.327 | 3.074 | 1.6935 / 53.2 | element 17 |
| 30 | 119.457 | 0.1 | air |  |
| 31 | 104.887 | 1.2 | 1.95 / 29.37 | element 18 |
| 32 | 24.444 | 5.209 | 1.5168 / 63.88 | element 19 |
| 33 | -46.867 | 0.1 | air |  |
| 34 | 37.52 | 2.904 | 1.64 / 60.19 | element 20 |
| 35 | 224.916 | 1 | air |  |
| 36 | 30.011 | 1.2 | 1.883 / 40.66 | element 21 |
| 37 | 18.287 | 4.085 | air |  |
| 38 | 76.702 | 3.755 | 1.84666 / 23.8 | element 22 |
| 39 | -23.239 | 1.2 | 1.883 / 40.66 | element 23 |
| 40 | 28.635 | 5.759 | air |  |
| 41 | 35.576 | 2.746 | 1.48749 / 70.32 | element 24 |
| 42 | 81.503 | 3.814 | air |  |
| 43 | -27.066 | 1.2 | 1.883 / 40.66 | element 25 |
| 44 | -67.449 | 0.1 | air |  |
| 45 | 51.239 | 3.982 | 1.71999 / 50.27 | element 26 |
| 46 | -496.232 | d46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.319 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.0 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.319 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.7 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.319 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
