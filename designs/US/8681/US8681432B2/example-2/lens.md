# Zoom lens, 10 elements, 18.15 to 68.98 mm, f/2.91 to 6

- lens: US8681432B2/example-2
- source: US8681432B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.15 to 68.98
- f_number: 2.91 to 6
- half_field_deg: 33.4 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 18.15 to 68.98 mm
at f/2.91 to 6, with a half field of 33.4 to 11.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 18.15 | 2.91 | 33.4 | 1.63 | 29.49 | 14.6 | 8.42 |
| 2 | 36.13 | 4.12 | 20.63 | 10.57 | 12.7 | 31.52 | 4.39 |
| 3 | 68.98 | 6 | 11.15 | 23.08 | 1.16 | 44.6 | 4.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.908 | 1.85 | 1.84666 / 23.8 | element 1 |
| 2 | 37.323 | 5.95 | 1.7725 / 49.6 | element 2 |
| 3 | 231.928 | d3 | air |  |
| 4 | 1035.087 | 1.62 | 1.883 / 40.8 | element 3 |
| 5 | 17.968 | 7.23 | air |  |
| 6 | -69.079 | 1.22 | 1.6968 / 55.5 | element 4 |
| 7 | 41.351 | 0.44 | air |  |
| 8 | 30.195 | 4.42 | 1.84666 / 23.8 | element 5 |
| 9 | -836.949 | d9 | air |  |
| 10 | 16.989 | 4.73 | 1.7725 / 49.6 | element 6, asphere |
| 11 | infinity | 0.12 | air | asphere |
| 12 | 21.813 | 3.81 | 1.854 / 40.4 | element 7, asphere |
| 13 | -95.861 | 0.58 | 1.78472 / 25.7 | element 8 |
| 14 | 10.701 | 1.76 | air |  |
| 15 | -49.698 | 2.47 | 1.56907 / 71.3 | element 9 |
| 16 | -26.22 | 1.16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 139.279 | 4.19 | 1.6779 / 55.3 | element 10, asphere |
| 19 | -67.944 | d19 | air |  |
| 20 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.47 | 1.51633 / 64.1 |  |
| 22 | infinity | 2.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.725609 | -3.17517E-05 | -3.07295E-07 | 4.77829E-09 | -1.06641E-10 |
| 11 | 27263400000 | 7.95989E-05 | -1.44775E-06 | 0 | 0 |
| 12 | 5.66199 | -7.86793E-06 | -1.53476E-06 | -1.25669E-08 | 0 |
| 18 | 0 | 2.85271E-06 | 6.84413E-09 | -1.22411E-11 | -9.84034E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.15 | mm | 0.0726 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.48 | mm | 0.00992 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.4 deg, position 1 | 11.97 | mm | 0.239 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 36.13 | mm | 0.145 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.48 | mm | 0.0181 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.63 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68.98 | mm | 0.276 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.48 | mm | 0.0345 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.15 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 10.6768), `ih_2` (calculated 13.2527): the printed height
  is that without distortion.
