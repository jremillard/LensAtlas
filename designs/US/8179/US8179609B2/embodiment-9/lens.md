# Zoom lens, 22 elements, 7.8 to 169.34 mm, f/1.8 to 2.41

- lens: US8179609B2/embodiment-9
- source: US8179609B2
- example: Numerical Embodiment 9, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.8 to 169.34
- f_number: 1.8 to 2.41
- half_field_deg: 35.19 to 1.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements with spherical surfaces only. The focal length is 7.8 to
169.34 mm at f/1.8 to 2.41, with a half field of 35.19 to 1.86 degrees. The table gives 3 positions.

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
| 1 | 7.8 | 1.8 | 35.19 | 0.47 | 59.96 | 7.45 | 12.04 | 7.008044 |
| 2 | 16.41 | 1.79 | 18.53 | 21.39 | 24.28 | 14.28 | 19.98 | 7.01892 |
| 3 | 169.34 | 2.41 | 1.86 | 53.06 | 12.05 | 1.44 | 13.36 | 7.042088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -264.864 | 2.3 | 1.72047 / 34.7 | element 1 |
| 2 | 154.672 | 4.15 | air |  |
| 3 | 376.534 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 198.226 | 9.93 | 1.43875 / 94.9 | element 3 |
| 5 | -191.683 | 0.4 | air |  |
| 6 | 175.631 | 8.85 | 1.43387 / 95.1 | element 4 |
| 7 | -274.451 | 0.48 | air |  |
| 8 | 118.633 | 10.4 | 1.5924 / 68.3 | element 5 |
| 9 | -358.134 | 0.15 | air |  |
| 10 | 60.146 | 7.15 | 1.72916 / 54.7 | element 6 |
| 11 | 115.839 | d11 | air |  |
| 12 | 66.475 | 1 | 1.883 / 40.8 | element 7 |
| 13 | 14.865 | 7.25 | air |  |
| 14 | -52.846 | 7.26 | 1.80809 / 22.8 | element 8 |
| 15 | -13.333 | 0.75 | 1.883 / 40.8 | element 9 |
| 16 | 88.035 | 0.18 | air |  |
| 17 | 29.18 | 2.35 | 1.6668 / 33 | element 10 |
| 18 | 61.23 | d18 | air |  |
| 19 | -38.685 | 0.75 | 1.757 / 47.8 | element 11 |
| 20 | 78.41 | 2.05 | 1.84649 / 23.9 | element 12 |
| 21 | -963.952 | d21 | air |  |
| 22 | -145.703 | 3 | 1.64 / 60.1 | element 13 |
| 23 | -43.281 | 0.15 | air |  |
| 24 | 99.795 | 3.46 | 1.51633 / 64.1 | element 14 |
| 25 | -99.576 | d25 | air |  |
| 26 | infinity | 2 | air | stop |
| 27 | 65.397 | 5.5 | 1.51742 / 52.4 | element 15 |
| 28 | -39.725 | 1 | 1.834 / 37.2 | element 16 |
| 29 | -235.59 | 36 | air |  |
| 30 | -39.576 | 2.38 | 1.51633 / 64.1 | element 17 |
| 31 | -34.024 | 0.81 | air |  |
| 32 | 295.462 | 0.8 | 1.801 / 35 | element 18 |
| 33 | 33.171 | 5.33 | 1.50127 / 56.5 | element 19 |
| 34 | -92.205 | 0.15 | air |  |
| 35 | 79.874 | 4.91 | 1.48749 / 70.2 | element 20 |
| 36 | -41.371 | 0.85 | 1.883 / 40.8 | element 21 |
| 37 | -116.183 | 0.29 | air |  |
| 38 | 60.283 | 3.66 | 1.51633 / 64.1 | element 22 |
| 39 | -86.753 | 4.5 | air |  |
| 40 | infinity | 33 | 1.60859 / 46.4 |  |
| 41 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.99 | mm | 0.028 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.19 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 16.41 | mm | 0.0656 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.99 | mm | 0.028 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.53 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 169.34 | mm | 0.677 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.99 | mm | 0.0847 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.86 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.24982), `ih_2` (calculated 6.00722), `ih_3` (calculated
  5.72657): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 7.01892): one BF (6.99) printed for all positions; the
  table's paraxial focus is 7.019.
