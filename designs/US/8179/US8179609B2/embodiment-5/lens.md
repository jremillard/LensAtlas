# Zoom lens, 22 elements, 7.8 to 171.17 mm, f/1.8 to 2.67

- lens: US8179609B2/embodiment-5
- source: US8179609B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.8 to 171.17
- f_number: 1.8 to 2.67
- half_field_deg: 35.19 to 1.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements with spherical surfaces only. The focal length is 7.8 to
171.17 mm at f/1.8 to 2.67, with a half field of 35.19 to 1.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d18 | d21 | d29 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 1.8 | 35.19 | 0.68 | 52.45 | 5.96 | 35.74 | 8.033712 |
| 2 | 10.34 | 1.8 | 28 | 6.74 | 34.45 | 8.57 | 45.07 | 8.033005 |
| 3 | 171.17 | 2.67 | 1.84 | 51.77 | 6.58 | 1.44 | 35.05 | 8.010378 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -755.347 | 2.3 | 1.72047 / 34.7 | element 1 |
| 2 | 145.373 | 4.33 | air |  |
| 3 | 369.343 | 2.3 | 1.7552 / 27.5 | element 2 |
| 4 | 118.563 | 10.4 | 1.43875 / 95 | element 3 |
| 5 | -276.99 | 0.4 | air |  |
| 6 | 131.718 | 8.84 | 1.43387 / 95.1 | element 4 |
| 7 | -255.375 | 6.75 | air |  |
| 8 | 155.085 | 6.73 | 1.5924 / 68.3 | element 5 |
| 9 | -423.339 | 0.15 | air |  |
| 10 | 59.56 | 7.03 | 1.755 / 52.3 | element 6 |
| 11 | 142.467 | d11 | air |  |
| 12 | 119.523 | 1 | 1.883 / 40.8 | element 7 |
| 13 | 13.72 | 5.35 | air |  |
| 14 | -50.166 | 6.48 | 1.84666 / 23.8 | element 8 |
| 15 | -11.379 | 0.75 | 1.883 / 40.8 | element 9 |
| 16 | 82.736 | 0.18 | air |  |
| 17 | 26.449 | 2.2 | 1.6668 / 33 | element 10 |
| 18 | 66.763 | d18 | air |  |
| 19 | -28.997 | 0.75 | 1.7432 / 49.3 | element 11 |
| 20 | 46.522 | 2.88 | 1.84649 / 23.9 | element 12 |
| 21 | -5964.013 | d21 | air |  |
| 22 | infinity | 1 | air | stop |
| 23 | 2830.368 | 3.64 | 1.65844 / 50.9 | element 13 |
| 24 | -49.377 | 0.15 | air |  |
| 25 | 288.177 | 3.9 | 1.53172 / 48.8 | element 14 |
| 26 | -60.383 | 0.15 | air |  |
| 27 | 88.897 | 5.82 | 1.48749 / 70.2 | element 15 |
| 28 | -36.965 | 1 | 1.883 / 40.8 | element 16 |
| 29 | -133.791 | d29 | air |  |
| 30 | 45.023 | 5.93 | 1.48749 / 70.2 | element 17 |
| 31 | -81.516 | 0.72 | air |  |
| 32 | 687.959 | 1 | 1.883 / 40.8 | element 18 |
| 33 | 23.357 | 7.68 | 1.48749 / 70.2 | element 19 |
| 34 | -94.76 | 0.15 | air |  |
| 35 | 65.588 | 8 | 1.48749 / 70.2 | element 20 |
| 36 | -24.357 | 1 | 1.883 / 40.8 | element 21 |
| 37 | -414.432 | 2.32 | air |  |
| 38 | 114.894 | 6.03 | 1.56732 / 42.8 | element 22 |
| 39 | -33.513 | 4 | air |  |
| 40 | infinity | 33 | 1.60859 / 46.4 |  |
| 41 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.03 | mm | 0.0321 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.19 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.34 | mm | 0.0414 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.03 | mm | 0.0321 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.0 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 171.17 | mm | 0.685 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.03 | mm | 0.0856 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.84 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.16644), `ih_3` (calculated 5.67124): the printed height
  is that without distortion.
