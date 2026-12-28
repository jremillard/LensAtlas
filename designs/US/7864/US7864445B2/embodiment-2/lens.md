# Zoom lens, 23 elements, 72.14 to 193.97 mm, f/2.9

- lens: US7864445B2/embodiment-2
- source: US7864445B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.14 to 193.97
- f_number: 2.9
- half_field_deg: 16.7 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 72.14 to
193.97 mm at f/2.9, with a half field of 16.7 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d23 | d43 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.14 | 2.9 | 16.7 | 10.68 | 1.58 | 28.81 | 18.32 | 54.049709 |
| 2 | 135 | 2.9 | 9.1 | 26.38 | 13.38 | 14.37 | 5.25 | 54.060692 |
| 3 | 193.97 | 2.9 | 6.35 | 33.38 | 17.34 | 1.08 | 7.59 | 54.059644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 314.575 | 2.8 | 1.7495 / 35.3 | element 1 |
| 2 | 117.542 | 0.96 | air |  |
| 3 | 141.139 | 8.36 | 1.497 / 81.5 | element 2 |
| 4 | -300.657 | 0.15 | air |  |
| 5 | 75.124 | 6.81 | 1.497 / 81.5 | element 3 |
| 6 | 218.609 | d6 | air |  |
| 7 | 51.382 | 2.3 | 1.80518 / 25.4 | element 4 |
| 8 | 43.18 | 1.43 | air |  |
| 9 | 50.611 | 8.6 | 1.497 / 81.5 | element 5 |
| 10 | 33115.608 | d10 | air |  |
| 11 | -1003.993 | 1.4 | 1.804 / 46.6 | element 6 |
| 12 | 34.333 | 5.79 | air |  |
| 13 | -81.909 | 1.4 | 1.497 / 81.5 | element 7 |
| 14 | 36.914 | 5.39 | 1.84666 / 23.9 | element 8 |
| 15 | 341.176 | 2.84 | air |  |
| 16 | -57.998 | 1.4 | 1.6968 / 55.5 | element 9 |
| 17 | 3742.48 | d17 | air |  |
| 18 | 169.934 | 4.88 | 1.6779 / 55.3 | element 10 |
| 19 | -93.961 | 0.15 | air |  |
| 20 | 594.797 | 6.28 | 1.43387 / 95.1 | element 11 |
| 21 | -45.332 | 0.09 | air |  |
| 22 | -44.317 | 1.6 | 1.801 / 35 | element 12 |
| 23 | -93.196 | d23 | air |  |
| 24 | infinity | 0.4 | air | stop |
| 25 | 52.86 | 3.55 | 1.804 / 46.6 | element 13 |
| 26 | 160.464 | 0.2 | air |  |
| 27 | 51.23 | 3.52 | 1.7725 / 49.6 | element 14 |
| 28 | 82.622 | 1.7 | air |  |
| 29 | 4742.17 | 1.6 | 1.74 / 28.3 | element 15 |
| 30 | 37.278 | 7.58 | 1.497 / 81.5 | element 16 |
| 31 | -114.057 | 3.2 | air |  |
| 32 | 205.849 | 3.65 | 1.80518 / 25.4 | element 17 |
| 33 | -72.004 | 1.4 | 1.58313 / 59.4 | element 18 |
| 34 | 33.673 | 4.87 | air |  |
| 35 | -69.3 | 1.4 | 1.744 / 44.8 | element 19 |
| 36 | 1788.356 | 3.46 | air |  |
| 37 | 181.747 | 3.83 | 1.804 / 46.6 | element 20 |
| 38 | -82.196 | 3.16 | air |  |
| 39 | 265.558 | 8.91 | 1.48749 / 70.2 | element 21 |
| 40 | -27.996 | 2 | 1.834 / 37.2 | element 22 |
| 41 | -193.24 | 5 | air |  |
| 42 | 81.384 | 3.31 | 1.834 / 37.2 | element 23 |
| 43 | 307.388 | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.14 | mm | 0.289 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.1 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.1 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 193.97 | mm | 0.776 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.1 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 21.0619), `ih_3` (calculated 22.0401): the printed height
  is that without distortion.
