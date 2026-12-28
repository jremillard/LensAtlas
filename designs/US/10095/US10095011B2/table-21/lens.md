# Zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9

- lens: US10095011B2/table-21
- source: US10095011B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.9
- half_field_deg: 42 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 19 elements
and 3 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.9, with a half field of 42 to
16.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42 | 2.796 | 21.573 | 7.37 | 37.497403 |
| 2 | 28.36 | 2.9 | 26.8 | 16.28 | 8.568 | 3.035 | 51.655427 |
| 3 | 48.5 | 2.9 | 16.3 | 31.927 | 1.1 | 1 | 68.114684 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.418 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 116.562 | 4.919 | 1.7725 / 49.6 | element 2 |
| 3 | 399.631 | 0.15 | air |  |
| 4 | 58.904 | 5.44 | 1.7725 / 49.6 | element 3 |
| 5 | 141.429 | d5 | air |  |
| 6 | 76.59 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 52.848 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.738 | 10.555 | air |  |
| 9 | -41.158 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 54.083 | 0.647 | air |  |
| 11 | 39.975 | 5.107 | 1.59551 / 39.2 | element 7 |
| 12 | -29.412 | 1.698 | air |  |
| 13 | -19.368 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 112.517 | 3.324 | 1.84666 / 23.8 | element 9 |
| 15 | -45.494 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 51.429 | 1.2 | 1.84666 / 23.8 | element 10 |
| 18 | 41.143 | 4.467 | 1.83481 / 42.7 | element 11 |
| 19 | -67.028 | 0.2 | air | asphere |
| 20 | 38.776 | 4.342 | 1.497 / 81.6 | element 12 |
| 21 | -837.668 | 2.285 | air |  |
| 22 | -35.794 | 1.637 | 1.883 / 40.8 | element 13 |
| 23 | 112.389 | d23 | air |  |
| 24 | 38.802 | 7.951 | 1.497 / 81.6 | element 14 |
| 25 | -41.732 | 1 | air |  |
| 26 | -1416.037 | 2 | 1.84666 / 23.8 | element 15 |
| 27 | 80.556 | 0.5 | 1.52972 / 42.7 | element 16 |
| 28 | 412.606 | 2.137 | air | asphere |
| 29 | -64.326 | 1 | 1.90366 / 31.3 | element 17 |
| 30 | 80.112 | 5.9 | 1.497 / 81.6 | element 18 |
| 31 | -36.795 | 1 | air |  |
| 32 | -267.159 | 5.727 | 1.744 / 44.8 | element 19 |
| 33 | -40.714 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.7E-05 | -3.432E-08 | 1.658E-10 | -4.525E-13 | 6.761E-16 |
| 19 | 0 | -2.771E-06 | -1.861E-09 | -4.742E-12 | 3.439E-14 | 0 |
| 28 | 0 | 2.556E-05 | 5.477E-09 | 2.109E-11 | -6.647E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.66 | mm | 0.207 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.12 | mm | 0.272 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
