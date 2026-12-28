# Zoom lens, 23 elements, 10.5 to 389.75 mm, f/2 to 4

- lens: US8179609B2/embodiment-6
- source: US8179609B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 389.75
- f_number: 2 to 4
- half_field_deg: 27.65 to 0.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 10.5 to
389.75 mm at f/2 to 4, with a half field of 27.65 to 0.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d28 | d45 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.5 | 2 | 27.65 | 1.11 | 128.18 | 10.75 | 14.29 | 9.850169 |
| 2 | 56.74 | 2 | 5.54 | 87.62 | 21.7 | 27.82 | 17.19 | 9.858794 |
| 3 | 389.75 | 4 | 0.81 | 123.45 | 9.43 | 2.17 | 19.28 | 9.823318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19301.78 | 3 | 1.8061 / 40.9 | element 1 |
| 2 | 202.516 | 0.88 | air |  |
| 3 | 194.296 | 13.71 | 1.43387 / 95.1 | element 2 |
| 4 | -243.941 | 10.21 | air |  |
| 5 | 188.011 | 7.81 | 1.43387 / 95.1 | element 3 |
| 6 | 1582.239 | 0.2 | air |  |
| 7 | 157.477 | 7.02 | 1.43387 / 95.1 | element 4 |
| 8 | 466.036 | 0.2 | air |  |
| 9 | 117.921 | 7.91 | 1.43387 / 95.1 | element 5 |
| 10 | 304.547 | d10 | air |  |
| 11 | 1604.466 | 1 | 1.883 / 40.8 | element 6 |
| 12 | 21.661 | 7.46 | air |  |
| 13 | -51.352 | 0.9 | 1.816 / 46.6 | element 7 |
| 14 | 307.087 | 0.7 | air |  |
| 15 | 42.981 | 5.33 | 1.80809 / 22.8 | element 8 |
| 16 | -91.985 | 0.45 | air |  |
| 17 | -256.169 | 1.1 | 1.816 / 46.6 | element 9 |
| 18 | 102.422 | d18 | air |  |
| 19 | -62.236 | 1.3 | 1.717 / 47.9 | element 10 |
| 20 | 69.568 | 2.69 | 1.84649 / 23.9 | element 11 |
| 21 | 462.652 | d21 | air |  |
| 22 | 1889.513 | 5.28 | 1.60738 / 56.8 | element 12 |
| 23 | -54.718 | 0.15 | air |  |
| 24 | 50.333 | 7.92 | 1.51823 / 58.9 | element 13 |
| 25 | -107.561 | 0.35 | air |  |
| 26 | 37.75 | 9.01 | 1.48749 / 70.2 | element 14 |
| 27 | -67.3 | 1.5 | 1.834 / 37.2 | element 15 |
| 28 | 48.501 | d28 | air |  |
| 29 | infinity | 1 | air | stop |
| 30 | 704.545 | 3.5 | 1.48749 / 70.2 | element 16 |
| 31 | -45.672 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 151.874 | 48.91 | air |  |
| 33 | -101.801 | 5.47 | 1.51742 / 52.4 | element 18 |
| 34 | -38.679 | 0.15 | air |  |
| 35 | 537.796 | 1.2 | 1.7725 / 49.6 | element 19 |
| 36 | 129.74 | 5.3 | 1.51742 / 52.4 | element 20 |
| 37 | -60.602 | 0.4 | air |  |
| 38 | 50.575 | 7.42 | 1.51742 / 52.4 | element 21 |
| 39 | -40.018 | 1.2 | 1.883 / 40.8 | element 22 |
| 40 | 81.56 | 0.15 | air |  |
| 41 | 31.27 | 5.9 | 1.48749 / 70.2 | element 23 |
| 42 | 152.056 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.84 | mm | 0.0394 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.65 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 56.74 | mm | 0.227 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.84 | mm | 0.0394 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.54 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 389.75 | mm | 1.56 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.84 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.81 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.30706), `ih_2` (calculated 5.68529), `ih_3` (calculated
  5.63506): the printed height is that without distortion.
