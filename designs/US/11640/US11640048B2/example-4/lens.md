# Zoom lens, 14 elements, 56.66 to 242.5 mm, f/4.66 to 7.1

- lens: US11640048B2/example-4
- source: US11640048B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.66 to 242.5
- f_number: 4.66 to 7.1
- half_field_deg: 13.55 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 14 elements with spherical surfaces only. The focal
length is 56.66 to 242.5 mm at f/4.66 to 7.1, with a half field of 13.55 to 3.22 degrees. The table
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
| 1 | 56.66 | 4.66 | 13.55 | 5.29 | 20.11 | 20.52 | 19.93 | 19.19 |
| 2 | 120 | 6.45 | 6.49 | 31.1 | 11.35 | 12.46 | 12.35 | 43.59 |
| 3 | 242.5 | 7.1 | 3.22 | 60.29 | 3.78 | 9.77 | 1.99 | 64.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.161 | 4.01 | 1.48749 / 70.2 | element 1 |
| 2 | 517.689 | 0.19 | air |  |
| 3 | 68.798 | 1.59 | 1.804 / 46.5 | element 2 |
| 4 | 33.441 | 5 | 1.497 / 81.5 | element 3 |
| 5 | 187.847 | d5 | air |  |
| 6 | -76.37 | 1.27 | 1.734 / 51.5 | element 4 |
| 7 | 17.449 | 2.25 | 1.90366 / 31.3 | element 5 |
| 8 | 36.974 | d8 | air |  |
| 9 | -224.39 | 1.28 | 1.91082 / 35.3 | element 6 |
| 10 | 22.509 | 3.27 | 1.497 / 81.5 | element 7 |
| 11 | -57.451 | 0.18 | air |  |
| 12 | 29.278 | 2.44 | 1.76182 / 26.5 | element 8 |
| 13 | 4256.814 | 1.99 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -57.385 | 0.88 | 1.8 / 29.8 | element 9 |
| 16 | 31.316 | 4.67 | 1.51823 / 58.9 | element 10 |
| 17 | -27.281 | 0.19 | air |  |
| 18 | 42.756 | 3.05 | 1.7725 / 49.6 | element 11 |
| 19 | -140.236 | d19 | air |  |
| 20 | -217.902 | 1.29 | 1.48749 / 70.2 | element 12 |
| 21 | 35.049 | 3.24 | air |  |
| 22 | -12421.334 | 2.74 | 1.7552 / 27.5 | element 13 |
| 23 | -34.005 | 3.87 | air |  |
| 24 | -28.087 | 1.3 | 1.804 / 46.5 | element 14 |
| 25 | 108.247 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.66 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.19 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.55 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.59 | mm | 0.174 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.49 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 242.5 | mm | 0.97 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.21 | mm | 0.257 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.22 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
