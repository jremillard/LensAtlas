# Zoom lens, 20 elements, 8 to 136 mm, f/1.9 to 2.5

- lens: US11768348B2/example-5
- source: US11768348B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 136
- f_number: 1.9 to 2.5
- half_field_deg: 34.51 to 2.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
20 elements with spherical surfaces only. The focal length is 8 to 136 mm at f/1.9 to 2.5, with a
half field of 34.51 to 2.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.9 | 34.51 | 0.79 | 48.69 | 2.48 | 44.73 |
| 2 | 32.77 | 1.9 | 9.53 | 39.16 | 4.75 | 9.15 | 43.65 |
| 3 | 136 | 2.5 | 2.32 | 59.08 | 3.58 | 1.45 | 32.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -410.90301 | 2.2 | 1.78 / 35 | element 1 |
| 2 | 72.33718 | 1.32451 | air |  |
| 3 | 74.21341 | 23.73801 | 1.43387 / 95.1 | element 2 |
| 4 | -92.96069 | 11.52441 | air |  |
| 5 | 82.31845 | 10.43059 | 1.5924 / 68.3 | element 3 |
| 6 | -314.06785 | 0.15 | air |  |
| 7 | 59.18678 | 3.27925 | 1.76385 / 48.49 | element 4 |
| 8 | 83.64088 | d8 | air |  |
| 9 | 75.64379 | 0.9 | 1.882997 / 40.76 | element 5 |
| 10 | 17.50614 | 4.26893 | air |  |
| 11 | -36.57881 | 5.80444 | 1.808095 / 22.76 | element 6 |
| 12 | -12.49063 | 0.7 | 1.882997 / 40.76 | element 7 |
| 13 | 56.26671 | 0.2 | air |  |
| 14 | 38.31295 | 2.3728 | 1.6668 / 33.05 | element 8 |
| 15 | 571.58114 | d15 | air |  |
| 16 | -26.16746 | 0.7 | 1.756998 / 47.82 | element 9 |
| 17 | 41.34955 | 2.39204 | 1.84649 / 23.9 | element 10 |
| 18 | 1510.43396 | d18 | air |  |
| 19 | infinity | 2.3 | air | stop |
| 20 | -210.73026 | 3.07797 | 1.638539 / 55.38 | element 11 |
| 21 | -34.65762 | 0.15 | air |  |
| 22 | 110.97692 | 1.75519 | 1.568832 / 56.36 | element 12 |
| 23 | 265.80108 | 0.04585 | air |  |
| 24 | 54.81863 | 5.61394 | 1.517417 / 52.43 | element 13 |
| 25 | -29.04157 | 0.9 | 1.834807 / 42.71 | element 14 |
| 26 | -69.19488 | d26 | air |  |
| 27 | 54.52663 | 5.633 | 1.496999 / 81.54 | element 15 |
| 28 | -39.8774 | 3.20273 | air |  |
| 29 | -38.79021 | 1.4 | 1.83403 / 37.2 | element 16 |
| 30 | 52.01068 | 6.40229 | 1.48749 / 70.23 | element 17 |
| 31 | -39.99135 | 0.14452 | air |  |
| 32 | 71.80203 | 6.63161 | 1.50127 / 56.5 | element 18 |
| 33 | -30.20975 | 1.4 | 1.834807 / 42.71 | element 19 |
| 34 | -196.7374 | 0.14948 | air |  |
| 35 | 42.6021 | 4.76513 | 1.50127 / 56.5 | element 20 |
| 36 | -125.90882 | 4 | air |  |
| 37 | infinity | 33 | 1.60859 / 46.44 |  |
| 38 | infinity | 13.2 | 1.51633 / 64.14 |  |
| 39 | infinity | 7.47 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.47 | mm | 0.0299 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 32.77 | mm | 0.131 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.47 | mm | 0.0299 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.53 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.47 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.32 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 7.39293): printed BF 7.47 is the fixed last spacing;
  paraxial focus is 7.393.
- **Doubtful value** `ih_1` (calculated 5.07883): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 7.37293): same, paraxial 7.373.
- **Doubtful value** `bf_3` (calculated 7.37647): same, paraxial 7.376.
