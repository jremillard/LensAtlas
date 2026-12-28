# Zoom lens, 22 elements, 7.8 to 170.58 mm, f/1.8 to 2.61

- lens: US8179609B2/embodiment-10
- source: US8179609B2
- example: Numerical Embodiment 10, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.8 to 170.58
- f_number: 1.8 to 2.61
- half_field_deg: 35.19 to 1.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements with spherical surfaces only. The focal length is 7.8 to
170.58 mm at f/1.8 to 2.61, with a half field of 35.19 to 1.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d11 | d18 | d21 | d28 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 1.8 | 35.19 | 0.61 | 53.24 | 6.32 | 7.3 | 8.024467 |
| 2 | 11.26 | 1.8 | 26.03 | 9.17 | 33.06 | 9.16 | 16.09 | 8.024769 |
| 3 | 170.58 | 2.61 | 1.85 | 48.8 | 5.85 | 1.44 | 11.4 | 8.015831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -680.431 | 2 | 1.72047 / 34.7 | element 1 |
| 2 | 129.165 | 2.73 | air |  |
| 3 | 181.676 | 2 | 1.7552 / 27.5 | element 2 |
| 4 | 100.762 | 11.09 | 1.43875 / 94.9 | element 3 |
| 5 | -281.572 | 0.4 | air |  |
| 6 | 155.99 | 5.67 | 1.43387 / 95.1 | element 4 |
| 7 | -5232.758 | 0.53 | air |  |
| 8 | 106.9 | 9.86 | 1.5924 / 68.3 | element 5 |
| 9 | -277.87 | 0.15 | air |  |
| 10 | 56.125 | 6.34 | 1.755 / 52.3 | element 6 |
| 11 | 107.372 | d11 | air |  |
| 12 | 72.356 | 1 | 1.883 / 40.8 | element 7 |
| 13 | 14.917 | 8.29 | air |  |
| 14 | -43.73 | 6.76 | 1.80809 / 22.8 | element 8 |
| 15 | -12.427 | 0.75 | 1.883 / 40.8 | element 9 |
| 16 | 98.78 | 0.18 | air |  |
| 17 | 30.907 | 2.17 | 1.6668 / 33 | element 10 |
| 18 | 72.268 | d18 | air |  |
| 19 | -28.934 | 0.75 | 1.7432 / 49.3 | element 11 |
| 20 | 49.837 | 2.49 | 1.84649 / 23.9 | element 12 |
| 21 | -2461.973 | d21 | air |  |
| 22 | -343.561 | 3.41 | 1.65844 / 50.9 | element 13 |
| 23 | -41.308 | 0.15 | air |  |
| 24 | -141.322 | 2.03 | 1.53172 / 48.8 | element 14 |
| 25 | -78.049 | 0.15 | air |  |
| 26 | 77.33 | 6.02 | 1.48749 / 70.2 | element 15 |
| 27 | -31.695 | 1 | 1.883 / 40.8 | element 16 |
| 28 | -58.222 | d28 | air |  |
| 29 | infinity | 36 | air | stop |
| 30 | 44.519 | 5.42 | 1.48749 / 70.2 | element 17 |
| 31 | -74.737 | 1.31 | air |  |
| 32 | -162.457 | 1 | 1.883 / 40.8 | element 18 |
| 33 | 25.04 | 8.65 | 1.48749 / 70.2 | element 19 |
| 34 | -76.098 | 0.15 | air |  |
| 35 | 74.84 | 6.72 | 1.48749 / 70.2 | element 20 |
| 36 | -27.347 | 1 | 1.883 / 40.8 | element 21 |
| 37 | -195.243 | 0.29 | air |  |
| 38 | 66.614 | 5.87 | 1.56732 / 42.8 | element 22 |
| 39 | -40.862 | 4 | air |  |
| 40 | infinity | 33 | 1.60859 / 46.4 |  |
| 41 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.01 | mm | 0.032 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.19 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 11.26 | mm | 0.045 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.01 | mm | 0.032 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.03 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 170.58 | mm | 0.682 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.01 | mm | 0.0853 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.85 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.30892), `ih_2` (calculated 5.85915), `ih_3` (calculated
  5.74028): the printed height is that without distortion.
