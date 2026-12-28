# Zoom lens, 17 elements, 73 to 194.7 mm, f/4.1

- lens: US12769096B2/example-5
- source: US12769096B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 73 to 194.7
- f_number: 4.1
- half_field_deg: 16.51 to 6.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements with spherical surfaces only. The focal length is 73 to 194.7 mm at f/4.1, with a half
field of 16.51 to 6.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d26 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 73 | 4.1 | 16.51 | 6.41 | 27.93 | 5.37 | 73.57 |
| 2 | 109.97 | 4.1 | 11.13 | 19.33 | 15.01 | 9.61 | 69.32 |
| 3 | 194.7 | 4.1 | 6.34 | 34.28 | 0.05 | 3.15 | 75.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.253 | 5.82 | 1.497 / 81.5 | element 1 |
| 2 | -320.813 | 0.2 | air |  |
| 3 | 53.948 | 1.7 | 1.72825 / 28.5 | element 2 |
| 4 | 39.505 | 11.98 | 1.497 / 81.5 | element 3 |
| 5 | 275.101 | d5 | air |  |
| 6 | 3664.345 | 0.8 | 1.6968 / 55.5 | element 4 |
| 7 | 30.724 | 10.43 | air |  |
| 8 | -49.316 | 0.7 | 1.497 / 81.5 | element 5 |
| 9 | 72.002 | 3.59 | air |  |
| 10 | 53.349 | 3.89 | 1.71338 / 26 | element 6 |
| 11 | -98.322 | 0.7 | 1.85144 / 40.8 | element 7 |
| 12 | 137.147 | d12 | air |  |
| 13 | 84.795 | 3.68 | 1.762 / 40.1 | element 8 |
| 14 | -68.92 | 1.2 | 1.963 / 24.1 | element 9 |
| 15 | -211.479 | 1.4 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 55.767 | 1 | 1.863 / 41.5 | element 10 |
| 18 | 32.325 | 5.5 | 1.497 / 81.5 | element 11 |
| 19 | -81.243 | 2.21 | air |  |
| 20 | -50.125 | 1.3 | 1.59349 / 67 | element 12 |
| 21 | -150.536 | 25.76 | air |  |
| 22 | 282.52 | 2.93 | 1.83481 / 42.7 | element 13 |
| 23 | -63.197 | 0.15 | air |  |
| 24 | 62.805 | 5.93 | 1.497 / 81.5 | element 14 |
| 25 | -50.191 | 1.4 | 2.001 / 29.1 | element 15 |
| 26 | -785.392 | d26 | air |  |
| 27 | 152.251 | 1.26 | 1.95906 / 17.5 | element 16 |
| 28 | 249.861 | 1 | 1.48749 / 70.2 | element 17 |
| 29 | 32.261 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73 | mm | 0.292 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 73.57 | mm | 0.294 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.51 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 109.97 | mm | 0.44 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.32 | mm | 0.277 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.13 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 194.7 | mm | 0.779 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.78 | mm | 0.303 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.34 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.5529), `ih_3` (calculated 22.8329): the printed height
  is that without distortion.
