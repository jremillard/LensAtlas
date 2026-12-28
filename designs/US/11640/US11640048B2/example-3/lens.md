# Zoom lens, 11 elements, 103 to 388.48 mm, f/5.18 to 8.24

- lens: US11640048B2/example-3
- source: US11640048B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388.48
- f_number: 5.18 to 8.24
- half_field_deg: 11.86 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 11 elements with spherical surfaces only. The focal
length is 103 to 388.48 mm at f/5.18 to 8.24, with a half field of 11.86 to 3.19 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 5.18 | 11.86 | 18.23 | 42.44 | 32.34 | 23.03 | 41.1 |
| 2 | 200 | 6.7 | 6.17 | 58.18 | 28.95 | 18.85 | 14.52 | 76.59 |
| 3 | 388.48 | 8.24 | 3.19 | 88.23 | 1.76 | 16.69 | 6.46 | 114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.313 | 2.2 | 1.8515 / 40.8 | element 1 |
| 2 | 59.4 | 0.2 | air |  |
| 3 | 58.75 | 7.68 | 1.497 / 81.5 | element 2 |
| 4 | -311.05 | d4 | air |  |
| 5 | -91.242 | 1.17 | 1.72916 / 54.7 | element 3 |
| 6 | 30.792 | 2.91 | 1.90366 / 31.3 | element 4 |
| 7 | 72.188 | d7 | air |  |
| 8 | 48.06 | 5.56 | 1.497 / 81.5 | element 5 |
| 9 | -37.205 | 1.93 | air |  |
| 10 | -34.091 | 1.17 | 1.804 / 46.5 | element 6 |
| 11 | -76.576 | 6.66 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -483.942 | 1.19 | 1.90366 / 31.3 | element 7 |
| 14 | 39.404 | 4.99 | 1.51823 / 58.9 | element 8 |
| 15 | -46.069 | 0.21 | air |  |
| 16 | 41.211 | 3.06 | 1.62004 / 36.3 | element 9 |
| 17 | 278.576 | d17 | air |  |
| 18 | -83.154 | 2.04 | 1.84666 / 23.8 | element 10 |
| 19 | -47.929 | 4.2 | air |  |
| 20 | -47.194 | 1.18 | 1.59282 / 68.6 | element 11 |
| 21 | 36.699 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.1 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.59 | mm | 0.306 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 388.48 | mm | 1.55 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 114 | mm | 0.456 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 22.1529), `ih_2` (calculated 22.2935), `ih_3` (calculated
  22.1641): the printed height is that without distortion.
