# Zoom lens, 23 elements, 8 to 160 mm, f/1.9 to 2.74

- lens: US9739988B2/embodiment-6
- source: US9739988B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 160
- f_number: 1.9 to 2.74
- half_field_deg: 34.51 to 1.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 8 to 160
mm at f/1.9 to 2.74, with a half field of 34.51 to 1.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d18 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.9 | 34.51 | 0.8 | 57.77 | 10.1 | 0.96 |
| 2 | 35.77 | 1.89 | 8.74 | 38.42 | 8.55 | 13.92 | 8.74 |
| 3 | 160 | 2.74 | 1.97 | 53.06 | 9.41 | 1.45 | 5.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.12 | 2.3 | 1.801 / 35 | element 1 |
| 2 | 462.695 | 3.94 | air |  |
| 3 | -959.747 | 2.3 | 1.801 / 35 | element 2 |
| 4 | 91.054 | 17.39 | 1.497 / 81.5 | element 3 |
| 5 | -127.266 | 0.4 | air |  |
| 6 | 184.326 | 8.04 | 1.43387 / 95.1 | element 4 |
| 7 | -323.399 | 6.9 | air |  |
| 8 | 116.975 | 11 | 1.618 / 63.3 | element 5 |
| 9 | -225.193 | 0.15 | air |  |
| 10 | 63.153 | 5.48 | 1.7725 / 49.6 | element 6 |
| 11 | 114.604 | d11 | air |  |
| 12 | 50.1 | 0.9 | 1.883 / 40.8 | element 7 |
| 13 | 14.895 | 6.98 | air |  |
| 14 | -102.336 | 8.24 | 1.80809 / 22.8 | element 8 |
| 15 | -14.817 | 0.7 | 1.883 / 40.8 | element 9 |
| 16 | 59.724 | 0.2 | air |  |
| 17 | 25.261 | 2.94 | 1.6668 / 33 | element 10 |
| 18 | 49.419 | d18 | air |  |
| 19 | -391.926 | 0.75 | 1.7725 / 49.6 | element 11 |
| 20 | 33.745 | 2.92 | 1.69895 / 30.1 | element 12 |
| 21 | -777.664 | 2.75 | air |  |
| 22 | -26.308 | 0.75 | 1.7725 / 49.6 | element 13 |
| 23 | -76.578 | d23 | air |  |
| 24 | -91.16 | 3.34 | 1.63854 / 55.4 | element 14 |
| 25 | -34.513 | 0.15 | air |  |
| 26 | 185.188 | 1.6 | 1.51633 / 64.1 | element 15 |
| 27 | 238.935 | d27 | air |  |
| 28 | infinity | 1.3 | air | stop |
| 29 | 57.697 | 7.49 | 1.51742 / 52.4 | element 16 |
| 30 | -28.726 | 0.9 | 1.83481 / 42.7 | element 17 |
| 31 | -69.744 | 32.4 | air |  |
| 32 | 78.157 | 5.46 | 1.497 / 81.5 | element 18 |
| 33 | -51.198 | 14.07 | air |  |
| 34 | -50.184 | 1.4 | 1.83403 / 37.2 | element 19 |
| 35 | 27.375 | 5.52 | 1.48749 / 70.2 | element 20 |
| 36 | -132.597 | 0.14 | air |  |
| 37 | 55.26 | 7.35 | 1.50127 / 56.5 | element 21 |
| 38 | -21.926 | 1.4 | 1.83481 / 42.7 | element 22 |
| 39 | -59.639 | 0.15 | air |  |
| 40 | 55.783 | 5.38 | 1.50127 / 56.5 | element 23 |
| 41 | -44.931 | 4 | air |  |
| 42 | infinity | 33 | 1.60859 / 46.4 |  |
| 43 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 44 | infinity | 7.48 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.7 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35.77 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 40.7 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.74 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 160 | mm | 0.64 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.7 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.97 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.10606), `ih_2` (calculated 5.67206): the printed height
  is that without distortion.
