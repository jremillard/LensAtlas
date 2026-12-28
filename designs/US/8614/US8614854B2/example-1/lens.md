# Zoom lens, 19 elements, 72.2 to 290 mm, f/4.2 to 5.86

- lens: US8614854B2/example-1
- source: US8614854B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.2 to 290
- f_number: 4.2 to 5.86
- half_field_deg: 16.68 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus". It has 19
elements with spherical surfaces only. The focal length is 72.2 to 290 mm at f/4.2 to 5.86, with a
half field of 16.68 to 4.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.2 | 4.2 | 16.68 | 2.78 | 26.47 | 6.01 | 16.39 | 11.97 | 46.746198 |
| 2 | 135 | 4.67 | 9.1 | 32.18 | 14.15 | 24.56 | 10.16 | 10.82 | 47.848169 |
| 3 | 290 | 5.86 | 4.27 | 56.78 | 1.28 | 44.99 | 2.6 | 1.3 | 57.469551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.444 | 6.5 | 1.48749 / 70.2 | element 1 |
| 2 | 54691.362 | 0.15 | air |  |
| 3 | 97.867 | 2.4 | 1.6134 / 44.3 | element 2 |
| 4 | 43.715 | 9.82 | 1.497 / 81.5 | element 3 |
| 5 | 337.72 | d5 | air |  |
| 6 | -358.052 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 48.879 | 3.36 | air |  |
| 8 | -47.573 | 1.2 | 1.63854 / 55.4 | element 5 |
| 9 | 57.047 | 2.9 | 1.84666 / 23.8 | element 6 |
| 10 | -351.696 | d10 | air |  |
| 11 | 119.293 | 4.28 | 1.497 / 81.5 | element 7 |
| 12 | -55.282 | 0.15 | air |  |
| 13 | 79.913 | 4.69 | 1.60311 / 60.6 | element 8 |
| 14 | -46.795 | 1.3 | 1.85026 / 32.3 | element 9 |
| 15 | -361.577 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -40.084 | 1.2 | 1.70154 / 41.2 | element 10 |
| 18 | 37.914 | 3.81 | 1.80518 / 25.4 | element 11 |
| 19 | -151.434 | d19 | air |  |
| 20 | -236.025 | 2.9 | 1.6968 / 55.5 | element 12 |
| 21 | -45.412 | 0.15 | air |  |
| 22 | 91.423 | 4.77 | 1.60311 / 60.6 | element 13 |
| 23 | -33.874 | 1.2 | 1.84666 / 23.8 | element 14 |
| 24 | -204.484 | 0.15 | air |  |
| 25 | 56.181 | 2.32 | 1.7725 / 49.6 | element 15 |
| 26 | 166.987 | d26 | air |  |
| 27 | 105.084 | 1.2 | 1.883 / 40.8 | element 16 |
| 28 | 30.346 | 4.69 | air |  |
| 29 | -141.521 | 2.99 | 1.80518 / 25.4 | element 17 |
| 30 | -35.789 | 3.64 | air |  |
| 31 | -31.158 | 1.2 | 1.883 / 40.8 | element 18 |
| 32 | 177.055 | 2.14 | air |  |
| 33 | 62.632 | 3.42 | 1.69895 / 30.1 | element 19 |
| 34 | -205.77 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.2 | mm | 0.289 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.74 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.68 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.82 | mm | 0.191 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.41 | mm | 0.23 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.27 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 21.0689), `ih_3` (calculated 22.3182): the printed height
  is that without distortion.
