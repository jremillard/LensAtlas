# Zoom lens, 23 elements, 72.13 to 193.98 mm, f/2.9

- lens: US7864445B2/embodiment-4
- source: US7864445B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.13 to 193.98
- f_number: 2.9
- half_field_deg: 17 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 72.13 to
193.98 mm at f/2.9, with a half field of 17 to 6.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d17 | d22 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 72.13 | 2.9 | 17 | 1.98 | 24.9 | 14.04 | 55.077008 |
| 2 | 135 | 2.9 | 9.1 | 27.47 | 12.73 | 0.73 | 55.065777 |
| 3 | 193.98 | 2.9 | 6.35 | 36.56 | 1.08 | 3.28 | 55.083175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.396 | 2.8 | 1.7495 / 35.3 | element 1 |
| 2 | 96.817 | 1.92 | air |  |
| 3 | 141.267 | 6.63 | 1.497 / 81.5 | element 2 |
| 4 | -796.577 | 0.1 | air |  |
| 5 | 70.062 | 6.78 | 1.497 / 81.5 | element 3 |
| 6 | 160.912 | 15 | air |  |
| 7 | 60.738 | 2.2 | 1.7552 / 27.5 | element 4 |
| 8 | 52.804 | 2.43 | air |  |
| 9 | 71.24 | 8.45 | 1.43387 / 95.1 | element 5 |
| 10 | -708.169 | d10 | air |  |
| 11 | -297.561 | 1.4 | 1.804 / 46.6 | element 6 |
| 12 | 37.661 | 5.57 | air |  |
| 13 | -71.442 | 1.4 | 1.497 / 81.5 | element 7 |
| 14 | 41.86 | 5.23 | 1.84666 / 23.9 | element 8 |
| 15 | 852.898 | 2.51 | air |  |
| 16 | -62.738 | 1.4 | 1.6968 / 55.5 | element 9 |
| 17 | -418.998 | d17 | air |  |
| 18 | 173.45 | 4.69 | 1.6779 / 55.3 | element 10 |
| 19 | -72.652 | 0.15 | air |  |
| 20 | 883.115 | 5.85 | 1.497 / 81.5 | element 11 |
| 21 | -42.273 | 1.45 | 1.834 / 37.2 | element 12 |
| 22 | -132.104 | d22 | air |  |
| 23 | infinity | 0.39 | air | stop |
| 24 | 62.489 | 3.69 | 1.804 / 46.6 | element 13 |
| 25 | 346.067 | 0.2 | air |  |
| 26 | 56.94 | 5.26 | 1.7725 / 49.6 | element 14 |
| 27 | 121.261 | 1.67 | air |  |
| 28 | -292.931 | 1.6 | 1.74 / 28.3 | element 15 |
| 29 | 41.019 | 8 | 1.497 / 81.5 | element 16 |
| 30 | -94.863 | 3.2 | air |  |
| 31 | 2600.152 | 4.01 | 1.80518 / 25.4 | element 17 |
| 32 | -56.623 | 1.4 | 1.58313 / 59.4 | element 18 |
| 33 | 37.268 | 4.66 | air |  |
| 34 | -70.799 | 1.4 | 1.744 / 44.8 | element 19 |
| 35 | 1687.221 | 3.6 | air |  |
| 36 | 199.804 | 3.81 | 1.804 / 46.6 | element 20 |
| 37 | -85.157 | 4.81 | air |  |
| 38 | 218.272 | 9.53 | 1.48749 / 70.2 | element 21 |
| 39 | -30.19 | 2 | 1.834 / 37.2 | element 22 |
| 40 | -117.78 | 5 | air |  |
| 41 | 99.886 | 2.8 | 1.834 / 37.2 | element 23 |
| 42 | 265.603 | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.13 | mm | 0.289 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.1 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.0 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.1 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 193.98 | mm | 0.776 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.1 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 22.1506): the printed height is that without distortion.
