# Zoom lens, 21 elements, 103 to 495 mm, f/4.6 to 7.2

- lens: US11243385B2/example-1
- source: US11243385B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 495
- f_number: 4.6 to 7.2
- half_field_deg: 11.86 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 21 elements with spherical surfaces only. The focal length is 103 to 495 mm at
f/4.6 to 7.2, with a half field of 11.86 to 2.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d25 | d28 | d31 | d36 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.86 | 7.25 | 26 | 13.34 | 16.21 | 20.42 | 11.67 | 14.53 | 19.51 |
| 2 | 225 | 5.2 | 5.49 | 68.53 | 19.3 | 20.69 | 8.86 | 11.95 | 20.15 | 11.01 | 29.73 |
| 3 | 495 | 7.2 | 2.5 | 97.26 | 2.5 | 27.55 | 2 | 2.02 | 30.07 | 2.24 | 55.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.439 | 7.6 | 1.497 / 81.54 | element 1 |
| 2 | 541.742 | 0.2 | air |  |
| 3 | 124.674 | 2.7 | 1.83481 / 42.74 | element 2 |
| 4 | 66.426 | 11.37 | 1.497 / 81.54 | element 3 |
| 5 | 1553.873 | d5 | air |  |
| 6 | 502.135 | 1.5 | 1.72916 / 54.68 | element 4 |
| 7 | 56.262 | 4.52 | air |  |
| 8 | -51.317 | 1.5 | 1.497 / 81.54 | element 5 |
| 9 | 71.789 | 3.6 | 1.76182 / 26.52 | element 6 |
| 10 | -2285.939 | d10 | air |  |
| 11 | 50.664 | 6.74 | 1.43875 / 94.66 | element 7 |
| 12 | -88.025 | 0.2 | air |  |
| 13 | 48.786 | 6.1 | 1.62004 / 36.26 | element 8 |
| 14 | -95.684 | 1.6 | 1.95375 / 32.32 | element 9 |
| 15 | 75.879 | 5 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -36.113 | 1.2 | 1.5941 / 60.47 | element 10 |
| 18 | -89.48 | d18 | air |  |
| 19 | -213.979 | 4 | 1.69895 / 30.13 | element 11 |
| 20 | -39.128 | 0.2 | air |  |
| 21 | 116.172 | 5.5 | 1.48749 / 70.23 | element 12 |
| 22 | -35.878 | 1.2 | 2.0509 / 26.94 | element 13 |
| 23 | -131.552 | 0.2 | air |  |
| 24 | 45.954 | 3.28 | 1.497 / 81.54 | element 14 |
| 25 | 277.018 | d25 | air |  |
| 26 | 135.907 | 3.21 | 1.64769 / 33.79 | element 15 |
| 27 | -62.136 | 1.2 | 1.7725 / 49.6 | element 16 |
| 28 | 38.802 | d28 | air |  |
| 29 | 55.78 | 7.37 | 1.53172 / 48.84 | element 17 |
| 30 | -40.294 | 1.4 | 1.76182 / 26.52 | element 18 |
| 31 | -55.752 | d31 | air |  |
| 32 | -80.13 | 1.5 | 1.59282 / 68.63 | element 19 |
| 33 | 50.828 | 4.46 | air |  |
| 34 | -62.892 | 1.5 | 1.497 / 81.54 | element 20 |
| 35 | 66.944 | 4.21 | 1.72047 / 34.71 | element 21 |
| 36 | -350.979 | d36 | air |  |
| 37 | infinity | 1 | 1.51633 / 64.14 |  |
| 38 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.17 | mm | 0.0847 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 225 | mm | 0.9 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 31.39 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.49 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 495 | mm | 1.98 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 56.97 | mm | 0.247 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.5 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
