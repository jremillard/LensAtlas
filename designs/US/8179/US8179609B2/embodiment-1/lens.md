# Zoom lens, 22 elements, 7.8 to 170.68 mm, f/1.8 to 2.63

- lens: US8179609B2/embodiment-1
- source: US8179609B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.8 to 170.68
- f_number: 1.8 to 2.63
- half_field_deg: 35.19 to 1.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements with spherical surfaces only. The focal length is 7.8 to
170.68 mm at f/1.8 to 2.63, with a half field of 35.19 to 1.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d18 | d21 | d25 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 1.8 | 35.19 | 0.41 | 61.23 | 6.98 | 2.17 | 7.033586 |
| 2 | 20.67 | 1.8 | 14.9 | 27.98 | 18.97 | 15.28 | 8.56 | 7.033992 |
| 3 | 170.68 | 2.63 | 1.85 | 55.17 | 11.88 | 1.94 | 1.79 | 7.029215 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -210.024 | 2.3 | 1.72047 / 34.7 | element 1 |
| 2 | 145.102 | 4.91 | air |  |
| 3 | 491.656 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 236.1 | 8.88 | 1.43875 / 95 | element 3 |
| 5 | -196.805 | 0.4 | air |  |
| 6 | 152.079 | 11.02 | 1.43387 / 95.1 | element 4 |
| 7 | -147.909 | 6.94 | air |  |
| 8 | 136.777 | 7.72 | 1.5924 / 68.3 | element 5 |
| 9 | -441.404 | 0.15 | air |  |
| 10 | 62.631 | 6.49 | 1.72916 / 54.7 | element 6 |
| 11 | 131.205 | d11 | air |  |
| 12 | 72.053 | 1 | 1.883 / 40.8 | element 7 |
| 13 | 14.82 | 6.2 | air |  |
| 14 | -45.643 | 6.88 | 1.80809 / 22.8 | element 8 |
| 15 | -12.496 | 0.75 | 1.883 / 40.8 | element 9 |
| 16 | 94.745 | 0.18 | air |  |
| 17 | 30.451 | 2.41 | 1.6668 / 33 | element 10 |
| 18 | 82.062 | d18 | air |  |
| 19 | -38.647 | 0.75 | 1.757 / 47.8 | element 11 |
| 20 | 60.193 | 2.42 | 1.84649 / 23.9 | element 12 |
| 21 | -1560.081 | d21 | air |  |
| 22 | -172.49 | 3.22 | 1.64 / 60.1 | element 13 |
| 23 | -44.456 | 0.15 | air |  |
| 24 | 84.388 | 3.66 | 1.51633 / 64.1 | element 14 |
| 25 | -130.776 | d25 | air |  |
| 26 | infinity | 2 | air | stop |
| 27 | 63.114 | 6.26 | 1.51742 / 52.4 | element 15 |
| 28 | -38.329 | 1 | 1.834 / 37.2 | element 16 |
| 29 | -187.721 | 36 | air |  |
| 30 | -56.536 | 2.41 | 1.51633 / 64.1 | element 17 |
| 31 | -35.722 | 0.1 | air |  |
| 32 | -503.242 | 0.8 | 1.801 / 35 | element 18 |
| 33 | 30.789 | 5.54 | 1.50127 / 56.5 | element 19 |
| 34 | -125.107 | 0.15 | air |  |
| 35 | 61.177 | 5.93 | 1.48749 / 70.2 | element 20 |
| 36 | -36.075 | 0.85 | 1.883 / 40.8 | element 21 |
| 37 | -84.336 | 0.23 | air |  |
| 38 | 53.704 | 3.66 | 1.51633 / 64.1 | element 22 |
| 39 | -144.281 | 4.5 | air |  |
| 40 | infinity | 33 | 1.60859 / 46.4 |  |
| 41 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.01 | mm | 0.028 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.19 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.67 | mm | 0.0827 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.01 | mm | 0.028 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.9 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 170.68 | mm | 0.683 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.01 | mm | 0.0853 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.85 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.07276), `ih_2` (calculated 5.92718), `ih_3` (calculated
  5.70947): the printed height is that without distortion.
