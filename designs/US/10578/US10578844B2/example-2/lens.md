# Zoom lens, 25 elements, 71.4 to 196 mm, f/4.1

- lens: US10578844B2/example-2
- source: US10578844B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 4.1
- half_field_deg: 17.1 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 25 elements with spherical surfaces
only. The focal length is 71.4 to 196 mm at f/4.1, with a half field of 17.1 to 6.2 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.1 | 17.1 | 1 | 31.75 | 11.22 | 37.348579 |
| 2 | 140 | 4.1 | 8.7 | 28.185 | 14.785 | 1 | 37.3521 |
| 3 | 196 | 4.1 | 6.2 | 36.224 | 1 | 6.746 | 37.357483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.518 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 65.375 | 11.303 | 1.433848 / 95.23 | element 2 |
| 3 | -521.284 | 0.1 | air |  |
| 4 | 69.096 | 7.026 | 1.49782 / 82.57 | element 3 |
| 5 | 259.776 | d5 | air |  |
| 6 | 92.515 | 1.2 | 1.883 / 40.66 | element 4 |
| 7 | 29.776 | 5.926 | air |  |
| 8 | -92.5 | 1.2 | 1.5168 / 63.88 | element 5 |
| 9 | 31.244 | 5.682 | 1.84666 / 23.8 | element 6 |
| 10 | -1012.688 | 14.564 | air |  |
| 11 | -44.515 | 1.2 | 1.95 / 29.37 | element 7 |
| 12 | -127.638 | d12 | air |  |
| 13 | 99.131 | 1.2 | 1.95 / 29.37 | element 8 |
| 14 | 41.603 | 5.065 | 1.6779 / 50.67 | element 9 |
| 15 | -88.036 | d15 | air |  |
| 16 | 184.53 | 2.883 | 1.49782 / 82.57 | element 10 |
| 17 | -127.449 | 0.1 | air |  |
| 18 | infinity | 0.1 | air | stop |
| 19 | 68.409 | 2.965 | 1.49782 / 82.57 | element 11 |
| 20 | 2003.175 | 0.1 | air |  |
| 21 | 39.865 | 3.276 | 1.49782 / 82.57 | element 12 |
| 22 | 126.969 | 2.609 | air |  |
| 23 | -93.904 | 1.2 | 1.651 / 56.24 | element 13 |
| 24 | 16.856 | 3.445 | 1.85026 / 32.35 | element 14 |
| 25 | 25.191 | 17.785 | air |  |
| 26 | 35.428 | 1.2 | 1.84666 / 23.8 | element 15 |
| 27 | 21.655 | 5.108 | 1.49782 / 82.57 | element 16 |
| 28 | -171.432 | 0.1 | air |  |
| 29 | 33.206 | 3.538 | 1.49782 / 82.57 | element 17 |
| 30 | -872.482 | 0.1 | air |  |
| 31 | 39.698 | 3.189 | 1.49782 / 82.57 | element 18 |
| 32 | -218.559 | 1 | air |  |
| 33 | 34.641 | 1.2 | 1.883 / 40.66 | element 19 |
| 34 | 17.547 | 4.063 | air |  |
| 35 | 108.037 | 1.2 | 1.883 / 40.66 | element 20 |
| 36 | 17.905 | 2.721 | 1.84666 / 23.8 | element 21 |
| 37 | 31.029 | 5.953 | air |  |
| 38 | -20.014 | 1.2 | 1.83481 / 42.73 | element 22 |
| 39 | -33.721 | 0.1 | air |  |
| 40 | 155.95 | 5.037 | 1.80518 / 25.45 | element 23 |
| 41 | -26.603 | 5.976 | air |  |
| 42 | -21.724 | 1.2 | 1.883 / 40.66 | element 24 |
| 43 | -91.209 | 0.1 | air |  |
| 44 | 42.254 | 4.806 | 1.49782 / 82.57 | element 25 |
| 45 | -300.388 | d45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.319 | mm | 0.149 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.1 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.319 | mm | 0.149 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.7 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.319 | mm | 0.149 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
