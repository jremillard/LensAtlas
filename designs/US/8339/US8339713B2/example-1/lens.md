# Zoom lens, 17 elements, 56.09 to 293.9 mm, f/4.63 to 5.88

- lens: US8339713B2/example-1
- source: US8339713B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.09 to 293.9
- f_number: 4.63 to 5.88
- half_field_deg: 14.76 to 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 17 elements with spherical surfaces only. The focal
length is 56.09 to 293.9 mm at f/4.63 to 5.88, with a half field of 14.76 to 2.77 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d29 |
|---|---|---|---|---|---|---|
| 1 | 56.09 | 4.63 | 14.76 | 4.35 | 39.77 | 40.201572 |
| 2 | 129.95 | 4.91 | 6.16 | 43.24 | 24.45 | 44.876334 |
| 3 | 293.9 | 5.88 | 2.77 | 55.74 | 2.35 | 68.185191 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 267.2708 | 4.4 | 1.5168 / 64.1 | element 1 |
| 2 | -267.2701 | 0.2 | air |  |
| 3 | 76.5471 | 2 | 1.78472 / 25.68 | element 2 |
| 4 | 52.6873 | 8.2 | 1.497 / 81.54 | element 3 |
| 5 | 1207.6009 | d5 | air |  |
| 6 | -246.6847 | 1.2 | 1.741 / 52.67 | element 4 |
| 7 | 19.6258 | 3.8 | 1.84666 / 23.78 | element 5 |
| 8 | 44.5733 | 3.4 | air |  |
| 9 | -41.212 | 1.2 | 1.804 / 46.57 | element 6 |
| 10 | -357.8603 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 70.0435 | 3.1 | 1.6968 / 55.52 | element 7 |
| 13 | -211 | 0.2 | air |  |
| 14 | 69.6788 | 3.1 | 1.6968 / 55.52 | element 8 |
| 15 | -230 | 0.2 | air |  |
| 16 | 52.691 | 4.8 | 1.497 / 81.54 | element 9 |
| 17 | -52.6889 | 1.2 | 1.90366 / 31.27 | element 10 |
| 18 | 43.1764 | 0.2 | air |  |
| 19 | 29.0997 | 4.6 | 1.56384 / 60.67 | element 11 |
| 20 | -547.7122 | 17.2 | air |  |
| 21 | 522.7391 | 1.1 | 1.7725 / 49.61 | element 12 |
| 22 | 17.943 | 1.9 | 2.00069 / 25.46 | element 13 |
| 23 | 28.0061 | 3.2 | air |  |
| 24 | 49.1627 | 4.5 | 1.64769 / 33.8 | element 14 |
| 25 | -28.8622 | 3 | 1.72 / 50.23 | element 15 |
| 26 | -52.2713 | 2.8 | air |  |
| 27 | -26.8616 | 4 | 1.48749 / 70.41 | element 16 |
| 28 | -15.4005 | 1 | 1.801 / 34.96 | element 17 |
| 29 | -36.4531 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.09 | mm | 0.224 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.2 | mm | 0.161 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.76 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 129.95 | mm | 0.52 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.88 | mm | 0.18 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 293.9 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.2 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
