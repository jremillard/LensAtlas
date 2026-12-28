# Zoom lens, 15 elements, 69.5 to 294 mm, f/4.68 to 6.21

- lens: US10678030B2/example-2
- source: US10678030B2
- example: Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 69.5 to 294
- f_number: 4.68 to 6.21
- half_field_deg: 11.68 to 2.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 15 elements with spherical surfaces only. The
focal length is 69.5 to 294 mm at f/4.68 to 6.21, with a half field of 11.68 to 2.73 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d26 |
|---|---|---|---|---|---|---|
| 1 | 69.5 | 4.68 | 11.68 | 10.321 | 29.998 | 38.701794 |
| 2 | 100 | 4.68 | 8 | 39.61 | 25.487 | 38.689935 |
| 3 | 294 | 6.21 | 2.73 | 72.692 | 2 | 64.263902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.1938 | 5.55 | 1.5168 / 63.88 | element 1 |
| 2 | -530.9538 | 0.322 | air |  |
| 3 | 117.7624 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 44.0268 | 7.567 | 1.5168 / 63.88 | element 3 |
| 5 | 227.1507 | d5 | air |  |
| 6 | -203.0102 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 21.2424 | 3.233 | 1.80518 / 25.45 | element 5 |
| 8 | 48.8169 | 2.543 | air |  |
| 9 | -42.1537 | 1 | 1.6968 / 55.52 | element 6 |
| 10 | -6934.7369 | d10 | air |  |
| 11 | 47.3275 | 3.788 | 1.58913 / 61.22 | element 7 |
| 12 | -85.5332 | 0.2 | air |  |
| 13 | 32.0277 | 4.717 | 1.58913 / 61.22 | element 8 |
| 14 | -50.8314 | 1 | 1.801 / 34.92 | element 9 |
| 15 | 86.4846 | 2.418 | air |  |
| 16 | infinity | 7.395 | air | stop |
| 17 | 45.5887 | 1 | 1.801 / 34.92 | element 10 |
| 18 | 16.4065 | 5.108 | 1.48749 / 70.31 | element 11 |
| 19 | -171.1242 | 0.227 | air |  |
| 20 | 27.3017 | 2.684 | 1.62004 / 36.4 | element 12 |
| 21 | 74.0712 | 3.565 | air |  |
| 22 | -111.4238 | 3.422 | 1.62004 / 36.4 | element 13 |
| 23 | -15.506 | 1 | 1.56883 / 56 | element 14 |
| 24 | 21.5605 | 20.1 | air |  |
| 25 | 44.9067 | 2.022 | 1.54814 / 45.79 | element 15 |
| 26 | 69.6291 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 69.5 | mm | 0.278 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.7 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.68 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.69 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.27 | mm | 0.257 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.73 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
