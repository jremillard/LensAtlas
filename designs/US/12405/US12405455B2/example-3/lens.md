# Camera lens, 25 elements, 8 mm, f/1.9

- lens: US12405455B2/example-3
- source: US12405455B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 1.9
- half_field_deg: 34.51
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It
has 25 elements with spherical surfaces only. The focal length is 8 mm at f/1.9, with a half field
of 34.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -171.783 | 2.3 | 1.801 / 35 | element 1 |
| 2 | 360.342 | 3.32 | air |  |
| 3 | 2449.824 | 2.3 | 1.801 / 35 | element 2 |
| 4 | 93.547 | 17.69 | 1.497 / 81.5 | element 3 |
| 5 | -127.73 | 0.4 | air |  |
| 6 | 164.755 | 8.9 | 1.43387 / 95.1 | element 4 |
| 7 | -323.842 | 6.9 | air |  |
| 8 | 119.088 | 10.53 | 1.618 / 63.3 | element 5 |
| 9 | -260.35 | 0.15 | air |  |
| 10 | 65.966 | 5.53 | 1.7725 / 49.6 | element 6 |
| 11 | 113.238 | 0.83 | air |  |
| 12 | 108.681 | 2.33 | 1.7725 / 49.6 | element 7 |
| 13 | 149.799 | 0.8 | air |  |
| 14 | 67.372 | 0.9 | 1.883 / 40.8 | element 8 |
| 15 | 14.158 | 6.41 | air |  |
| 16 | -64.571 | 7.14 | 1.8081 / 22.8 | element 9 |
| 17 | -13.488 | 0.7 | 1.883 / 40.8 | element 10 |
| 18 | 76.051 | 0.2 | air |  |
| 19 | 26.817 | 2.89 | 1.6668 / 33 | element 11 |
| 20 | 63.291 | 54.59 | air |  |
| 21 | -43.87 | 0.75 | 1.7725 / 49.6 | element 12 |
| 22 | 30.844 | 3.77 | 1.69895 / 30.1 | element 13 |
| 23 | -80.916 | 2.22 | air |  |
| 24 | -28.353 | 0.75 | 1.7725 / 49.6 | element 14 |
| 25 | -60.179 | 6.51 | air |  |
| 26 | -122.743 | 3.62 | 1.63854 / 55.4 | element 15 |
| 27 | -33.339 | 0.15 | air |  |
| 28 | -178.655 | 2.66 | 1.51633 / 64.1 | element 16 |
| 29 | -58.384 | 0.99 | air |  |
| 30 | infinity | 1.3 | air | stop |
| 31 | 84.875 | 6.24 | 1.51742 / 52.4 | element 17 |
| 32 | -30.166 | 0.9 | 1.83481 / 42.7 | element 18 |
| 33 | -88.784 | 32.4 | air |  |
| 34 | 82.335 | 5.14 | 1.497 / 81.5 | element 19 |
| 35 | -52.958 | 9.14 | air |  |
| 36 | -451.214 | 1.4 | 1.83403 / 37.2 | element 20 |
| 37 | 24.017 | 5.09 | 1.48749 / 70.2 | element 21 |
| 38 | 137.787 | 0.36 | air |  |
| 39 | 64.625 | 7.1 | 1.50127 / 56.5 | element 22 |
| 40 | -22.356 | 1.4 | 1.83481 / 42.7 | element 23 |
| 41 | -69.828 | 3.34 | air |  |
| 42 | 71.892 | 5.2 | 1.48749 / 70.2 | element 24 |
| 43 | -44.146 | 0.5 | air |  |
| 44 | -86.855 | 2.1 | 1.497 / 81.5 | element 25 |
| 45 | -64.323 | 4 | air |  |
| 46 | infinity | 33 | 1.60859 / 46.4 |  |
| 47 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 48 | infinity | 7.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 7.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.51 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 5.08399): the printed height is that without distortion.
