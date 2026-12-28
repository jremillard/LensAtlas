# Zoom lens, 21 elements, 9.5 to 185.25 mm, f/1.85 to 2.85

- lens: US8477429B2/embodiment-3
- source: US8477429B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 185.25
- f_number: 1.85 to 2.85
- half_field_deg: 30.07 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 21 elements with spherical surfaces only. The focal length is 9.5 to
185.25 mm at f/1.85 to 2.85, with a half field of 30.07 to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.85 | 30.07 | 0.65 | 53.75 | 5.1 |
| 2 | 38.85 | 1.8 | 8.06 | 35.96 | 13.38 | 10.15 |
| 3 | 185.25 | 2.85 | 1.7 | 52.03 | 6.32 | 1.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 600.261 | 2.2 | 1.7552 / 27.5 | element 1 |
| 2 | 81.461 | 11.42 | 1.497 / 81.6 | element 2 |
| 3 | -290.956 | 7.63 | air |  |
| 4 | 86.701 | 7.86 | 1.62041 / 60.3 | element 3 |
| 5 | 3044.71 | 0.15 | air |  |
| 6 | 66.016 | 6.01 | 1.72916 / 54.7 | element 4 |
| 7 | 145.708 | d7 | air |  |
| 8 | 111.445 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 16.812 | 4.65 | air |  |
| 10 | -47.842 | 0.7 | 1.816 / 46.6 | element 6 |
| 11 | 33.779 | 2.24 | air |  |
| 12 | 28.944 | 5.2 | 1.80518 / 25.4 | element 7 |
| 13 | -29.192 | 0.54 | air |  |
| 14 | -24.664 | 0.7 | 1.788 / 47.4 | element 8 |
| 15 | 132.572 | d15 | air |  |
| 16 | -28.806 | 0.75 | 1.7432 / 49.3 | element 9 |
| 17 | 37.218 | 3.81 | 1.84666 / 23.9 | element 10 |
| 18 | 449.023 | d18 | air |  |
| 19 | infinity | 1.8 | air | stop |
| 20 | -1521.79 | 3.79 | 1.72342 / 38 | element 11 |
| 21 | -56.635 | 0.2 | air |  |
| 22 | 62.045 | 4.71 | 1.51112 / 60.5 | element 12 |
| 23 | -62.896 | 0.2 | air |  |
| 24 | 51.363 | 7.33 | 1.48749 / 70.2 | element 13 |
| 25 | -37.536 | 0.6 | air |  |
| 26 | -34.877 | 1.66 | 1.834 / 37.2 | element 14 |
| 27 | 171.367 | 31 | air |  |
| 28 | 53.779 | 6.08 | 1.50137 / 56.4 | element 15 |
| 29 | -60.639 | 0.2 | air |  |
| 30 | -294.279 | 1.4 | 1.834 / 37.2 | element 16 |
| 31 | 23.59 | 7.58 | 1.50137 / 56.4 | element 17 |
| 32 | -115.543 | 0.2 | air |  |
| 33 | 53.827 | 7.13 | 1.51633 / 64.2 | element 18 |
| 34 | -32.845 | 1.5 | air |  |
| 35 | -31.53 | 2.1 | 1.63555 / 22.7 | element 19 |
| 36 | -27.54 | 1.4 | 1.804 / 46.6 | element 20 |
| 37 | 208.408 | 0.3 | air |  |
| 38 | 48.872 | 5.58 | 1.50137 / 56.4 | element 21 |
| 39 | -46.227 | 5 | air |  |
| 40 | infinity | 30 | 1.60342 / 38 |  |
| 41 | infinity | 16.2 | 1.51633 / 64.2 |  |
| 42 | infinity | 10.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 45.14 | mm | 0.181 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.07 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 38.85 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 45.14 | mm | 0.181 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.06 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 185.25 | mm | 0.741 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 45.14 | mm | 0.181 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.24682), `ih_2` (calculated 5.68975): the printed height
  is that without distortion.
