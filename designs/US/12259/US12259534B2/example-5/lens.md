# Zoom lens, 13 elements, 49.72 to 242.97 mm, f/4.5 to 7.1

- lens: US12259534B2/example-5
- source: US12259534B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 49.72 to 242.97
- f_number: 4.5 to 7.1
- half_field_deg: 15.36 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and optical apparatus". It has 13
elements with spherical surfaces only. The focal length is 49.72 to 242.97 mm at f/4.5 to 7.1, with
a half field of 15.36 to 3.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d5 | d8 | d11 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 49.72 | 4.5 | 15.36 | 2.02 | 2.57 | 21.59 | 2.66 | 17.81 | 22.52 | 20.72 |
| 2 | 153.03 | 6.8 | 5.1 | 51.34 | 4.77 | 3.53 | 21.8 | 8.32 | 11.16 | 38.3 |
| 3 | 242.97 | 7.1 | 3.22 | 67 | 2.02 | 1.92 | 25.14 | 1.62 | 1.95 | 55.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.496 | 1.2 | 1.8515 / 40.8 | element 1 |
| 2 | 40.223 | 6.14 | 1.497 / 81.5 | element 2 |
| 3 | -457.189 | d3 | air |  |
| 4 | 79.212 | 1 | 2.001 / 29.1 | element 3 |
| 5 | 40.897 | d5 | air |  |
| 6 | -44.478 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 300.87 | 2.02 | 1.85478 / 24.8 | element 5 |
| 8 | -78.566 | d8 | air |  |
| 9 | 39.166 | 2.86 | 1.48749 / 70.2 | element 6 |
| 10 | -265.887 | 0.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -29.254 | 0.8 | 1.618 / 63.4 | element 7 |
| 13 | 61.405 | 1.67 | 1.85478 / 24.8 | element 8 |
| 14 | -243.699 | d14 | air |  |
| 15 | 222.427 | 0.8 | 2.0509 / 26.9 | element 9 |
| 16 | 30.476 | 5.19 | 1.59282 / 68.6 | element 10 |
| 17 | -35.498 | 0.33 | air |  |
| 18 | 31.929 | 4.57 | 1.51633 / 64.1 | element 11 |
| 19 | -86.557 | d19 | air |  |
| 20 | -92.521 | 2.49 | 1.85478 / 24.8 | element 12 |
| 21 | -34.205 | 3.4 | air |  |
| 22 | -27.375 | 1 | 1.7725 / 49.6 | element 13 |
| 23 | 39.674 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.72 | mm | 0.199 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.36 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 153.03 | mm | 0.612 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.1 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 242.97 | mm | 0.972 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.22 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 14.0651), `ih_3` (calculated 13.9702): the printed height
  is that without distortion.
