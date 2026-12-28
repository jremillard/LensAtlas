# Zoom lens, 23 elements, 72.12 to 193.98 mm, f/2.9

- lens: US7864445B2/embodiment-1
- source: US7864445B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.12 to 193.98
- f_number: 2.9
- half_field_deg: 16.7 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 72.12 to
193.98 mm at f/2.9, with a half field of 16.7 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d22 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.12 | 2.9 | 16.7 | 10.72 | 1.58 | 29.09 | 17.39 | 54.001906 |
| 2 | 135 | 2.9 | 9.1 | 26.51 | 13.45 | 14.44 | 4.38 | 54.002566 |
| 3 | 193.98 | 2.9 | 6.35 | 33.79 | 17.3 | 1.09 | 6.62 | 53.973538 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 289.168 | 2.8 | 1.7495 / 35.3 | element 1 |
| 2 | 113.925 | 0.96 | air |  |
| 3 | 136.073 | 8.52 | 1.497 / 81.5 | element 2 |
| 4 | -299.563 | 0.1 | air |  |
| 5 | 73.1 | 6.66 | 1.497 / 81.5 | element 3 |
| 6 | 190.324 | d6 | air |  |
| 7 | 51.002 | 2.2 | 1.80518 / 25.4 | element 4 |
| 8 | 43.113 | 1.55 | air |  |
| 9 | 51.352 | 8.51 | 1.497 / 81.5 | element 5 |
| 10 | -15551.359 | d10 | air |  |
| 11 | -1008.202 | 1.4 | 1.804 / 46.6 | element 6 |
| 12 | 34.486 | 5.76 | air |  |
| 13 | -81.184 | 1.4 | 1.497 / 81.5 | element 7 |
| 14 | 37.378 | 5.33 | 1.84666 / 23.9 | element 8 |
| 15 | 352.647 | 2.83 | air |  |
| 16 | -57.635 | 1.4 | 1.6968 / 55.5 | element 9 |
| 17 | -199731.253 | d17 | air |  |
| 18 | 153.392 | 5.04 | 1.6779 / 55.3 | element 10 |
| 19 | -90.419 | 0.15 | air |  |
| 20 | 1051.897 | 6.5 | 1.497 / 81.5 | element 11 |
| 21 | -41.538 | 1.45 | 1.834 / 37.2 | element 12 |
| 22 | -104.544 | d22 | air |  |
| 23 | infinity | 0.39 | air | stop |
| 24 | 59.41 | 3.24 | 1.804 / 46.6 | element 13 |
| 25 | 173.026 | 0.49 | air |  |
| 26 | 42.341 | 3.38 | 1.7725 / 49.6 | element 14 |
| 27 | 62.133 | 1.85 | air |  |
| 28 | 350.253 | 1.6 | 1.74 / 28.3 | element 15 |
| 29 | 34.471 | 6.87 | 1.497 / 81.5 | element 16 |
| 30 | -135.21 | 3.7 | air |  |
| 31 | 260.157 | 3.69 | 1.80518 / 25.4 | element 17 |
| 32 | -64.844 | 1.4 | 1.58313 / 59.4 | element 18 |
| 33 | 33.633 | 4.89 | air |  |
| 34 | -67.742 | 1.4 | 1.744 / 44.8 | element 19 |
| 35 | 1881.652 | 3.46 | air |  |
| 36 | 192.183 | 4.01 | 1.804 / 46.6 | element 20 |
| 37 | -73.493 | 2.48 | air |  |
| 38 | 164.169 | 8.87 | 1.48749 / 70.2 | element 21 |
| 39 | -29.142 | 2 | 1.834 / 37.2 | element 22 |
| 40 | -391.79 | 4.9 | air |  |
| 41 | 78.138 | 3.4 | 1.834 / 37.2 | element 23 |
| 42 | 306.537 | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.12 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 193.98 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 21.0396): the printed height is that without distortion.
