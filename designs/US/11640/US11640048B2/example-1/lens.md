# Zoom lens, 14 elements, 103 to 388.5 mm, f/5 to 7.1

- lens: US11640048B2/example-1
- source: US11640048B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388.5
- f_number: 5 to 7.1
- half_field_deg: 11.86 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 14 elements with spherical surfaces only. The focal
length is 103 to 388.5 mm at f/5 to 7.1, with a half field of 11.86 to 3.19 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d5 | d8 | d14 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 5 | 11.86 | 5.5 | 26.2 | 56.54 | 29.72 | 9.63 | 38.4 |
| 2 | 200 | 6.26 | 6.17 | 57.13 | 14.37 | 36.33 | 18.99 | 20.36 | 58.61 |
| 3 | 388.5 | 7.1 | 3.19 | 106.68 | 3.01 | 16.93 | 2 | 37.35 | 78.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.282 | 4.89 | 1.48749 / 70.2 | element 1 |
| 2 | 4709.206 | 0.2 | air |  |
| 3 | 134.167 | 2.5 | 1.7432 / 49.3 | element 2 |
| 4 | 61.569 | 6.64 | 1.497 / 81.5 | element 3 |
| 5 | 403.791 | d5 | air |  |
| 6 | -126.378 | 1.3 | 1.804 / 46.5 | element 4 |
| 7 | 29.248 | 3.36 | 2.001 / 29.1 | element 5 |
| 8 | 61.656 | d8 | air |  |
| 9 | 380.145 | 2.24 | 1.8919 / 37.1 | element 6 |
| 10 | 38.497 | 4.2 | 1.59282 / 68.6 | element 7 |
| 11 | -145.198 | 0.2 | air |  |
| 12 | 51.967 | 2.62 | 1.72825 / 28.5 | element 8 |
| 13 | 203.62 | 2.39 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1813.855 | 1.3 | 2.001 / 29.1 | element 9 |
| 16 | 56.675 | 4.92 | 1.48749 / 70.2 | element 10 |
| 17 | -62.454 | 0.2 | air |  |
| 18 | 62.951 | 3.71 | 1.734 / 51.5 | element 11 |
| 19 | -210.367 | d19 | air |  |
| 20 | 357.436 | 1.3 | 1.497 / 81.5 | element 12 |
| 21 | 42.882 | d21 | air |  |
| 22 | 246.554 | 6 | 1.80809 / 22.8 | element 13 |
| 23 | -84.837 | 1.63 | 1.713 / 53.9 | element 14 |
| 24 | 56.3 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.4 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.61 | mm | 0.234 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 388.5 | mm | 1.55 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.01 | mm | 0.312 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2577), `ih_3` (calculated 22.2612): the printed height
  is that without distortion.
