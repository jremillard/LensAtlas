# Zoom lens, 15 elements, 55.959 to 291.146 mm, f/4.6 to 6.43

- lens: US10310241B2/table-29
- source: US10310241B2
- example: Table 29, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.959 to 291.146
- f_number: 4.6 to 6.43
- half_field_deg: 14.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 55.959 to 291.146 mm at f/4.6 to 6.43, with a half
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.959 | 4.6 | 14.8 | 3.201 | 35.478 | 6.994 | 14.486 | 37.598548 |
| 2 | 135.025 | 5.19 | 6 | 45.662 | 13.3 | 11.211 | 10.269 | 47.08575 |
| 3 | 291.146 | 6.43 | 2.8 | 69.666 | 2.5 | 2.171 | 19.309 | 73.42857 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.765 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 588.992 | 0.15 | air |  |
| 3 | 97.196 | 1.7 | 1.79952 / 42.22 | element 2 |
| 4 | 39.169 | 8.21 | 1.48749 / 70.24 | element 3 |
| 5 | 451.941 | d5 | air |  |
| 6 | -172.825 | 0.9 | 1.72916 / 54.68 | element 4 |
| 7 | 22.024 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 44.314 | 2.63 | air |  |
| 9 | -38.158 | 0.8 | 1.6968 / 55.53 | element 6 |
| 10 | -136.863 | d10 | air |  |
| 11 | 85.555 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -188.58 | 1.64 | air |  |
| 13 | 34.217 | 4.92 | 1.59522 / 67.73 | element 8 |
| 14 | -56.73 | 1.1 | 1.8061 / 33.27 | element 9 |
| 15 | 136.465 | 2.851 | air |  |
| 16 | infinity | 13.105 | air | stop |
| 17 | 220.885 | 1 | 1.834 / 37.34 | element 10 |
| 18 | 30.589 | 1.664 | air |  |
| 19 | 60.865 | 4.392 | 1.497 / 81.55 | element 11 |
| 20 | -53.647 | 0.51 | air |  |
| 21 | 30.636 | 2.92 | 1.6968 / 55.53 | element 12 |
| 22 | 377.447 | d22 | air |  |
| 23 | -121.045 | 2.109 | 1.76182 / 26.52 | element 13 |
| 24 | -42.59 | 2 | air |  |
| 25 | -41.378 | 0.7 | 1.6968 / 55.53 | element 14 |
| 26 | 41.151 | d26 | air |  |
| 27 | 236.669 | 2.055 | 1.54072 / 47.23 | element 15 |
| 28 | -380.932 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.959 | mm | 0.224 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.602 | mm | 0.15 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.8 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 135.025 | mm | 0.54 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.087 | mm | 0.188 | printed | TABLE-US-00029 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 291.146 | mm | 1.16 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.429 | mm | 0.294 | printed | TABLE-US-00029 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
