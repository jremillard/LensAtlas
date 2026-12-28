# Zoom lens, 14 elements, 41.202 to 194.16 mm, f/3.9 to 7.15

- lens: US7796344B2/example-7
- source: US7796344B2
- example: Numerical Example 7, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.202 to 194.16
- f_number: 3.9 to 7.15
- half_field_deg: 15.92 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements with spherical surfaces only. The focal length is
41.202 to 194.16 mm at f/3.9 to 7.15, with a half field of 15.92 to 3.23 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 41.2015 | 3.90425 | 15.9191 | 2.5522 | 38.324 | 11.6995 | 4.4053 | 26.3749 | 7 | 1.031761 |
| 2 | 89.3994 | 4.07258 | 7.086 | 38.3334 | 19.3298 | 14.2015 | 9.3079 | 18.5146 | 10.0114 | 0.948696 |
| 3 | 194.16 | 7.14509 | 3.2323 | 43.0238 | 1.5 | 5.0616 | 12.2129 | 3.0265 | 65.5311 | 0.972321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.9758 | 1.5 | 1.878 / 38.2 | element 1 |
| 2 | 54.5842 | 5.004 | 1.5067 / 70.5 | element 2 |
| 3 | 1075.4113 | 0.1936 | air |  |
| 4 | 43.5144 | 5.4092 | 1.51728 / 69.7 | element 3 |
| 5 | 242.2934 | d5 | air |  |
| 6 | -80.3278 | 0.9 | 1.7567 / 36.3 | element 4 |
| 7 | 24.3106 | 2.818 | 1.82114 / 24.1 | element 5 |
| 8 | 152.9876 | 1 | air |  |
| 9 | -1049.553 | 1 | 1.7567 / 36.3 | element 6 |
| 10 | 24.1581 | 2.3075 | 1.84666 / 23.8 | element 7 |
| 11 | 59.6208 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 143.6378 | 1.8888 | 1.66547 / 55.2 | element 8 |
| 14 | -74.5495 | 0.2005 | air |  |
| 15 | 44.8361 | 3.2963 | 1.5254 / 70.5 | element 9 |
| 16 | -32.5743 | 0.9 | 1.84666 / 23.9 | element 10 |
| 17 | -172.0539 | d17 | air |  |
| 18 | 52.1391 | 2.3769 | 1.7847 / 26.1 | element 11 |
| 19 | -78.226 | 0.9999 | 1.82027 / 29.7 | element 12 |
| 20 | 37.6805 | d20 | air |  |
| 21 | 141.3574 | 2.3749 | 1.70154 / 41.1 | element 13 |
| 22 | -51.3574 | d22 | air |  |
| 23 | -46.7174 | 0.7743 | 1.497 / 81.6 | element 14 |
| 24 | 55.2261 | d24 | air |  |
| 25 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2015 | mm | 0.165 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03191 | mm | 0.0206 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.9191 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 89.3994 | mm | 0.358 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.94925 | mm | 0.0447 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.086 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 194.16 | mm | 0.777 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.97392 | mm | 0.0971 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2323 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
