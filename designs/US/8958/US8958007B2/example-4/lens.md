# Zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8

- lens: US8958007B2/example-4
- source: US8958007B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 50
- f_number: 3.6 to 5.8
- half_field_deg: 36.44 to 15.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements with spherical surfaces only. The focal length is 18.5 to 50 mm at
f/3.6 to 5.8, with a half field of 36.44 to 15.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 34.53 | 5.12 | 2.05 | 4.47 | 35.4 |
| 2 | 30.98 | 4.4 | 23.79 | 12.66 | 5.49 | 1.67 | 3.87 | 48.41 |
| 3 | 50 | 5.8 | 15.28 | 1.02 | 6.05 | 1.11 | 2.98 | 67.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250.873 | 3.3 | 1.48749 / 70.2 | element 1 |
| 2 | -262.904 | 0.5 | air |  |
| 3 | 40.809 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 19.223 | 7.02 | air |  |
| 5 | 224.619 | 1.2 | 1.804 / 46.6 | element 3 |
| 6 | 19.278 | 5.31 | air |  |
| 7 | 24.298 | 3.2 | 1.78472 / 25.7 | element 4 |
| 8 | 54.59 | d8 | air |  |
| 9 | 49.652 | 2 | 1.51633 / 64.1 | element 5 |
| 10 | -97.997 | d10 | air |  |
| 11 | -32.8 | 0.9 | 1.7725 / 49.6 | element 6 |
| 12 | -94.332 | d12 | air |  |
| 13 | 29.029 | 3 | 1.62299 / 58.2 | element 7 |
| 14 | -38.318 | 1.04 | air |  |
| 15 | infinity | 0.97 | air | stop |
| 16 | 18.093 | 2.5 | 1.60311 / 60.6 | element 8 |
| 17 | 62.17 | 0.77 | air |  |
| 18 | -43.475 | 2.49 | 1.738 / 32.3 | element 9 |
| 19 | 16.336 | d19 | air |  |
| 20 | 97.685 | 2.5 | 1.51742 / 52.4 | element 10 |
| 21 | -23.503 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.4 | mm | 0.142 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 30.98 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.41 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.79 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.93 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.28 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.8297): the printed height is that without distortion.
