# Zoom lens, 14 elements, 103.01 to 388.5 mm, f/5 to 7.1

- lens: US11640048B2/example-2
- source: US11640048B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.01 to 388.5
- f_number: 5 to 7.1
- half_field_deg: 11.86 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 14 elements with spherical surfaces only. The focal
length is 103.01 to 388.5 mm at f/5 to 7.1, with a half field of 11.86 to 3.19 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103.01 | 5 | 11.86 | 6.47 | 30.69 | 28.18 | 26.16 | 45.82 |
| 2 | 200 | 6.45 | 6.17 | 42.44 | 16.51 | 17.62 | 17.76 | 78.95 |
| 3 | 388.5 | 7.1 | 3.19 | 84.47 | 4.6 | 11.27 | 2.32 | 112.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.669 | 5.79 | 1.48749 / 70.2 | element 1 |
| 2 | 463.451 | 7.39 | air |  |
| 3 | 100.246 | 2.4 | 1.804 / 46.5 | element 2 |
| 4 | 46.951 | 7.86 | 1.497 / 81.5 | element 3 |
| 5 | 351.536 | d5 | air |  |
| 6 | -112.275 | 1.28 | 1.734 / 51.5 | element 4 |
| 7 | 24.869 | 3.02 | 1.90366 / 31.3 | element 5 |
| 8 | 52.139 | d8 | air |  |
| 9 | -182.78 | 1.29 | 1.91082 / 35.3 | element 6 |
| 10 | 34.15 | 4.91 | 1.497 / 81.5 | element 7 |
| 11 | -73.207 | 0.19 | air |  |
| 12 | 43.583 | 3.52 | 1.76182 / 26.5 | element 8 |
| 13 | -1301.014 | 1.97 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -81.734 | 1.2 | 1.8 / 29.8 | element 9 |
| 16 | 46.53 | 6.81 | 1.51823 / 58.9 | element 10 |
| 17 | -38.903 | 0.19 | air |  |
| 18 | 62.953 | 3.06 | 1.7725 / 49.6 | element 11 |
| 19 | -283.794 | d19 | air |  |
| 20 | -131.11 | 1.3 | 1.48749 / 70.2 | element 12 |
| 21 | 54.266 | 4.45 | air |  |
| 22 | 1243.863 | 2.72 | 1.7552 / 27.5 | element 13 |
| 23 | -60.113 | 10.02 | air |  |
| 24 | -59.709 | 1.3 | 1.804 / 46.5 | element 14 |
| 25 | 155.743 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.01 | mm | 0.412 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.82 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 78.95 | mm | 0.316 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 388.5 | mm | 1.55 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 112.66 | mm | 0.451 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
