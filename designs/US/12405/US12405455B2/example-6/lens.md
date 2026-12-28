# Zoom lens, 24 elements, 11 to 440 mm, f/2.1 to 4.1

- lens: US12405455B2/example-6
- source: US12405455B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 440
- f_number: 2.1 to 4.1
- half_field_deg: 26.57 to 0.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
24 elements with spherical surfaces only. The focal length is 11 to 440 mm at f/2.1 to 4.1, with a
half field of 26.57 to 0.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11 | 2.1 | 26.57 | 10 | 1.43 | 125.3 | 10.04 | 3.5 |
| 2 | 218.22 | 2.1 | 1.44 | 108.86 | 6.19 | 2.96 | 17.8 | 14.46 |
| 3 | 440 | 4.1 | 0.72 | 113.65 | 11.14 | 22.17 | 2.3 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.095 | 7.49 | 1.43387 / 95.1 | element 1 |
| 2 | 744.347 | 1 | air |  |
| 3 | 611.406 | 3 | 1.801 / 35 | element 2 |
| 4 | 179.646 | 1.07 | air |  |
| 5 | 180.854 | 14.73 | 1.43387 / 95.1 | element 3 |
| 6 | -616.575 | 11.15 | air |  |
| 7 | 206.49 | 7.85 | 1.43387 / 95.1 | element 4 |
| 8 | 1434.65 | 0.2 | air |  |
| 9 | 143.338 | 5.46 | 1.43387 / 95.1 | element 5 |
| 10 | 229.576 | 0.2 | air |  |
| 11 | 118.792 | 8.23 | 1.43387 / 95.1 | element 6 |
| 12 | 293.076 | d12 | air |  |
| 13 | 157.514 | 1 | 1.834 / 37.2 | element 7 |
| 14 | 27.285 | 8.17 | air |  |
| 15 | -53.185 | 0.9 | 1.7725 / 49.6 | element 8 |
| 16 | 48.123 | 0.7 | air |  |
| 17 | 39.025 | 7.61 | 1.8081 / 22.8 | element 9 |
| 18 | -58.658 | d18 | air |  |
| 19 | -36.219 | 1.1 | 1.7725 / 49.6 | element 10 |
| 20 | -16640.477 | d20 | air |  |
| 21 | -62.809 | 1.3 | 1.713 / 53.9 | element 11 |
| 22 | 37.542 | 3.41 | 1.834 / 37.2 | element 12 |
| 23 | 123.493 | d23 | air |  |
| 24 | 622.004 | 3.95 | 1.74951 / 35.3 | element 13 |
| 25 | -65.214 | 1 | air |  |
| 26 | -78.813 | 1.53 | 1.51823 / 58.9 | element 14 |
| 27 | -74.268 | d27 | air |  |
| 28 | infinity | 1 | air | stop |
| 29 | 91.777 | 9.43 | 1.74951 / 35.3 | element 15 |
| 30 | -37.804 | 1.5 | 2.001 / 29.1 | element 16 |
| 31 | 174.214 | 1 | air |  |
| 32 | 84.52 | 8.31 | 1.48749 / 70.2 | element 17 |
| 33 | -39.356 | 1.5 | 1.883 / 40.8 | element 18 |
| 34 | -60.994 | 50 | air |  |
| 35 | 163.915 | 4.64 | 1.51742 / 52.4 | element 19 |
| 36 | -55.32 | 2.54 | air |  |
| 37 | 36.082 | 1.2 | 1.7859 / 44.2 | element 20 |
| 38 | 15.322 | 6.5 | 1.51742 / 52.4 | element 21 |
| 39 | 69.483 | 2.01 | air |  |
| 40 | 100.129 | 5.44 | 1.54814 / 45.8 | element 22 |
| 41 | -2364.899 | 1.2 | 1.7725 / 49.6 | element 23 |
| 42 | 29.077 | 0.67 | air |  |
| 43 | 20.807 | 4.04 | 1.497 / 81.5 | element 24 |
| 44 | 614.656 | 3.8 | air |  |
| 45 | infinity | 34.37 | 1.60859 / 46.4 |  |
| 46 | infinity | 13.75 | 1.5168 / 64.2 |  |
| 47 | infinity | 7.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.57 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 218.22 | mm | 0.873 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.9 | mm | 0.109 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 1.44 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 440 | mm | 1.76 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.9 | mm | 0.22 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.72 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 5.38009): the printed height is that without distortion.
