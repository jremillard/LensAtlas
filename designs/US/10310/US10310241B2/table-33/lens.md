# Zoom lens, 15 elements, 56 to 291.999 mm, f/4.6 to 6.48

- lens: US10310241B2/table-33
- source: US10310241B2
- example: Table 33, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56 to 291.999
- f_number: 4.6 to 6.48
- half_field_deg: 14.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 56 to 291.999 mm at f/4.6 to 6.48, with a half
field of 14.8 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56 | 4.6 | 14.8 | 3 | 36.367 | 14.122 | 2.544 | 15.309 | 37.60337 |
| 2 | 123.12 | 5.6 | 6.6 | 47.542 | 19.174 | 12.549 | 3.685 | 14.168 | 56.372049 |
| 3 | 291.999 | 6.48 | 2.8 | 86.031 | 2.5 | 15.563 | 1.913 | 15.94 | 70.041225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.014 | 5.94 | 1.48749 / 70.24 | element 1 |
| 2 | 915.456 | 0.15 | air |  |
| 3 | 121.231 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 47.604 | 8.21 | 1.48749 / 70.24 | element 3 |
| 5 | 748.965 | d5 | air |  |
| 6 | -190.634 | 0.9 | 1.741 / 52.64 | element 4 |
| 7 | 23.71 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 47.887 | 2.63 | air |  |
| 9 | -37.671 | 0.8 | 1.618 / 63.33 | element 6 |
| 10 | -145.43 | d10 | air |  |
| 11 | 93.946 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -101.424 | 1.64 | air |  |
| 13 | 33.772 | 4.92 | 1.59522 / 67.73 | element 8 |
| 14 | -51.804 | 1.1 | 1.8061 / 33.27 | element 9 |
| 15 | 119.681 | 2.851 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 63.455 | 1 | 1.834 / 37.34 | element 10 |
| 18 | 24.801 | 3.719 | air |  |
| 19 | 30.359 | 4.392 | 1.497 / 81.55 | element 11 |
| 20 | -87.115 | 0.51 | air |  |
| 21 | 42.618 | 2.92 | 1.6968 / 55.53 | element 12 |
| 22 | 226.723 | d22 | air |  |
| 23 | -126.233 | 2.109 | 1.76182 / 26.52 | element 13 |
| 24 | -40.199 | 2 | air |  |
| 25 | -36.365 | 0.7 | 1.6968 / 55.53 | element 14 |
| 26 | 37.591 | d26 | air |  |
| 27 | 51.84 | 2.055 | 1.51742 / 52.43 | element 15 |
| 28 | 87.69 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56 | mm | 0.224 | printed | TABLE-US-00033 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.6 | mm | 0.15 | printed | TABLE-US-00033 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.8 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 123.12 | mm | 0.492 | printed | TABLE-US-00033 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.366 | mm | 0.225 | printed | TABLE-US-00033 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.6 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 291.999 | mm | 1.17 | printed | TABLE-US-00033 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.026 | mm | 0.28 | printed | TABLE-US-00033 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
