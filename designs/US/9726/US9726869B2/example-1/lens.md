# Zoom lens, 20 elements, 71.4 to 194 mm, f/4.1

- lens: US9726869B2/example-1
- source: US9726869B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 194
- f_number: 4.1
- half_field_deg: 17.4 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and production method for variable magnification optical system". It has 20 elements with
spherical surfaces only. The focal length is 71.4 to 194 mm at f/4.1, with a half field of 17.4 to
6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d36 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.1 | 17.4 | 2.435 | 25.093 | 15.877 | 63.691882 |
| 2 | 135 | 4.1 | 8.9 | 27.748 | 13.529 | 2.127 | 63.693431 |
| 3 | 194 | 4.1 | 6.2 | 37.096 | 1.423 | 4.886 | 63.69168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.3879 | 3.25 | 1.48749 / 70.31 | element 1 |
| 2 | 399.4846 | 16.2331 | air |  |
| 3 | 151.1551 | 2 | 1.90366 / 31.27 | element 2 |
| 4 | 77.336 | 6.2 | 1.49782 / 82.57 | element 3 |
| 5 | -417.8459 | 0.1 | air |  |
| 6 | 72.3229 | 5.2 | 1.49782 / 82.57 | element 4 |
| 7 | 810.3397 | d7 | air |  |
| 8 | -398.4538 | 1.3 | 1.83481 / 42.73 | element 5 |
| 9 | 49.6681 | 3.9 | air |  |
| 10 | -83.0944 | 1.25 | 1.618 / 63.34 | element 6 |
| 11 | 54.611 | 2.55 | 1.84666 / 23.8 | element 7 |
| 12 | 399.854 | 1.45 | air |  |
| 13 | -70.8083 | 1.25 | 1.72916 / 54.61 | element 8 |
| 14 | 84.023 | 2.15 | 1.84666 / 23.8 | element 9 |
| 15 | infinity | d15 | air |  |
| 16 | 204.9027 | 5.2 | 1.717 / 47.98 | element 10 |
| 17 | -32.631 | 1.4 | 1.90366 / 31.27 | element 11 |
| 18 | -73.679 | d18 | air |  |
| 19 | infinity | 0.4 | air | stop |
| 20 | 49.2393 | 3.75 | 1.7725 / 49.62 | element 12 |
| 21 | infinity | 0.3 | air |  |
| 22 | 35.5052 | 4.9 | 1.49782 / 82.57 | element 13 |
| 23 | -162.241 | 1.85 | 1.90366 / 31.27 | element 14 |
| 24 | 41.994 | 14.35 | air |  |
| 25 | infinity | 0.5 | air |  |
| 26 | 85.3575 | 4 | 1.80518 / 25.45 | element 15 |
| 27 | -47.552 | 1.2 | 1.60311 / 60.69 | element 16 |
| 28 | 54.4401 | 4 | air |  |
| 29 | -254.0256 | 1.2 | 2.00069 / 25.46 | element 17 |
| 30 | 63.7889 | 3.9 | air |  |
| 31 | 81.7216 | 4 | 1.58913 / 61.22 | element 18 |
| 32 | -81.7216 | 0.7 | air |  |
| 33 | 77.7312 | 4.2 | 1.71999 / 50.27 | element 19 |
| 34 | -77.7312 | 6.5 | air |  |
| 35 | -41.7728 | 2 | 1.834 / 37.18 | element 20 |
| 36 | -200.4805 | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 63.693 | mm | 0.255 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.4 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.693 | mm | 0.255 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.693 | mm | 0.255 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
