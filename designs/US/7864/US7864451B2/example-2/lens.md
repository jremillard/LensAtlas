# Telephoto lens, 15 elements, 102.76 mm, f/2.92

- lens: US7864451B2/example-2
- source: US7864451B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.76
- f_number: 2.92
- half_field_deg: 11.89
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 102.76 mm
at f/2.92, with a half field of 11.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.939 | 5.5 | 1.72916 / 54.7 | element 1 |
| 2 | -129.916 | 0.15 | air |  |
| 3 | 45.121 | 5 | 1.72916 / 54.7 | element 2 |
| 4 | 261.572 | 1.58 | air |  |
| 5 | -193.606 | 1.8 | 1.801 / 35 | element 3 |
| 6 | 40.159 | 0.78 | air |  |
| 7 | 38.532 | 6 | 1.497 / 81.5 | element 4 |
| 8 | -144.418 | 1.31 | air |  |
| 9 | -309.953 | 1.4 | 1.72047 / 34.7 | element 5 |
| 10 | 29.015 | 4.4 | air |  |
| 11 | -68.881 | 1.3 | 1.53172 / 48.8 | element 6 |
| 12 | 32.727 | 4.39 | 1.84666 / 23.9 | element 7 |
| 13 | -783.124 | 22.56 | air |  |
| 14 | infinity | 2.14 | air |  |
| 15 | infinity | 3.66 | air | stop |
| 16 | -58.005 | 2.2 | 1.834 / 37.2 | element 8 |
| 17 | -47.059 | 18.9 | air |  |
| 18 | 109.879 | 4 | 1.618 / 63.4 | element 9 |
| 19 | -76.894 | 0.5 | air |  |
| 20 | 68.986 | 5.48 | 1.72916 / 54.7 | element 10 |
| 21 | -63.781 | 2 | 1.84666 / 23.8 | element 11 |
| 22 | 244.721 | 3 | air |  |
| 23 | -255.687 | 3 | 1.84666 / 23.9 | element 12 |
| 24 | -76.933 | 1.5 | 1.71999 / 50.2 | element 13 |
| 25 | 38.715 | 6.04 | air |  |
| 26 | -89.278 | 2.5 | 1.6398 / 34.5 | element 14 |
| 27 | -170.526 | 0.15 | air |  |
| 28 | 52.375 | 4 | 1.7432 / 49.3 | element 15 |
| 29 | 268.404 | 47.33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.76 | mm | 0.411 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 47.33 | mm | 0.189 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.89 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
