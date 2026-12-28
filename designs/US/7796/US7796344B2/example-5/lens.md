# Zoom lens, 16 elements, 46.202 to 192.834 mm, f/3.97 to 5.84

- lens: US7796344B2/example-5
- source: US7796344B2
- example: Numerical Example 5, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.202 to 192.834
- f_number: 3.97 to 5.84
- half_field_deg: 13.41 to 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements with spherical surfaces only. The focal length is
46.202 to 192.834 mm at f/3.97 to 5.84, with a half field of 13.41 to 3.18 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 46.2021 | 3.96589 | 13.4051 | 1.2 | 17.8126 | 14.6195 | 2.7154 | 23.1848 |
| 2 | 93.1218 | 3.41298 | 6.5844 | 26.5739 | 16.0634 | 9.7262 | 6.515 | 18.871 |
| 3 | 192.8345 | 5.83505 | 3.1782 | 30.8067 | 1.5284 | 2.0014 | 14.0847 | 47.6345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.8691 | 1.2999 | 1.84666 / 23.8 | element 1 |
| 2 | 66.3039 | 5.9706 | 1.497 / 81.6 | element 2 |
| 3 | -228.109 | 0.1 | air |  |
| 4 | 35.3166 | 5.1325 | 1.48749 / 70.4 | element 3 |
| 5 | 86.3138 | d5 | air |  |
| 6 | 87.5005 | 0.7256 | 1.834 / 37.3 | element 4 |
| 7 | 18.8431 | 3.6187 | air |  |
| 8 | 25.4279 | 2.3183 | 1.84666 / 23.8 | element 5 |
| 9 | 79.8812 | 10.3395 | air |  |
| 10 | -43.2081 | 0.7 | 1.68966 / 53 | element 6 |
| 11 | 31.9948 | 0.1 | air |  |
| 12 | 21.4871 | 1.6787 | 1.84666 / 23.8 | element 7 |
| 13 | 26.7997 | 6.0442 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -894.9749 | 1.958 | 1.497 / 81.6 | element 8 |
| 16 | -46.1527 | 0.1 | air |  |
| 17 | -1236.8475 | 1.7199 | 1.497 / 81.6 | element 9 |
| 18 | -64.6293 | 0.1 | air |  |
| 19 | 57.9208 | 0.7 | 1.92286 / 20.9 | element 10 |
| 20 | 40.6529 | 2.7212 | 1.497 / 81.6 | element 11 |
| 21 | -69.3664 | 0.1 | air |  |
| 22 | 32.5689 | 3.3117 | 1.497 / 81.6 | element 12 |
| 23 | -39.3657 | 0.7 | 1.883 / 40.8 | element 13 |
| 24 | -108.4111 | d24 | air |  |
| 25 | -70.5218 | 0.7 | 1.8042 / 46.5 | element 14 |
| 26 | 35.9903 | d26 | air |  |
| 27 | 64.1902 | 2.3801 | 1.7552 / 27.5 | element 15 |
| 28 | -42.0966 | 0.167 | air |  |
| 29 | 42.2897 | 0.9274 | 1.83481 / 42.7 | element 16 |
| 30 | 18.4854 | d30 | air |  |
| 31 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 32 | infinity | 1.01774 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.2021 | mm | 0.185 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.01774 | mm | 0.0231 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4051 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 93.1218 | mm | 0.372 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.05534 | mm | 0.0466 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.5844 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 192.8345 | mm | 0.771 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.98741 | mm | 0.0964 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1782 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
