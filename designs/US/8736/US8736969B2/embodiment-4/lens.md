# Zoom lens, 23 elements, 10 to 400.02 mm, f/2.2 to 3.8

- lens: US8736969B2/embodiment-4
- source: US8736969B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 400.02
- f_number: 2.2 to 3.8
- half_field_deg: 28.81 to 0.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 10 to
400.02 mm at f/2.2 to 3.8, with a half field of 28.81 to 0.79 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.2 | 28.81 | 0.66 | 87.71 | 31.45 | 1.48 |
| 2 | 400.02 | 3.8 | 0.79 | 91.91 | 19.19 | 1.89 | 8.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1225.539 | 3 | 1.83481 / 42.7 | element 1 |
| 2 | 165.517 | 1.1 | air |  |
| 3 | 173.193 | 15.09 | 1.43387 / 95.1 | element 2 |
| 4 | -299.252 | 6.88 | air |  |
| 5 | 162.204 | 15.24 | 1.43387 / 95.1 | element 3 |
| 6 | -441.043 | 0.2 | air |  |
| 7 | 127.481 | 12.29 | 1.43387 / 95.1 | element 4 |
| 8 | 976.944 | 0.2 | air |  |
| 9 | 91.332 | 10.09 | 1.43387 / 95.1 | element 5 |
| 10 | 191.653 | d10 | air |  |
| 11 | 166.661 | 1 | 1.883 / 40.8 | element 6 |
| 12 | 27.236 | 6.81 | air |  |
| 13 | -48.075 | 0.9 | 1.816 / 46.6 | element 7 |
| 14 | 52.686 | 1.59 | air |  |
| 15 | 77.83 | 5.71 | 1.80809 / 22.8 | element 8 |
| 16 | -48.026 | 0.35 | air |  |
| 17 | -66.391 | 1.1 | 1.816 / 46.6 | element 9 |
| 18 | -572.2 | d18 | air |  |
| 19 | -50.175 | 1.3 | 1.717 / 47.9 | element 10 |
| 20 | 45.885 | 2.74 | 1.84649 / 23.9 | element 11 |
| 21 | 235.814 | d21 | air |  |
| 22 | 181.801 | 5.05 | 1.62041 / 60.3 | element 12 |
| 23 | -59.656 | 0.1 | air |  |
| 24 | 115.764 | 4.73 | 1.51633 / 64.1 | element 13 |
| 25 | -87.373 | 0.12 | air |  |
| 26 | 76.706 | 3.2 | 1.48749 / 70.2 | element 14 |
| 27 | 306.193 | 1.3 | 1.6398 / 34.5 | element 15 |
| 28 | 237.299 | d28 | air |  |
| 29 | infinity | 0.1 | air | stop |
| 30 | 38.068 | 8.99 | 1.48749 / 70.2 | element 16 |
| 31 | -43.209 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 31.781 | 50 | air |  |
| 33 | -110.294 | 3.58 | 1.48749 / 70.2 | element 18 |
| 34 | -33.72 | 2 | air |  |
| 35 | 85.972 | 1.2 | 1.7859 / 44.2 | element 19 |
| 36 | 28.212 | 5.97 | 1.51742 / 52.4 | element 20 |
| 37 | -74.786 | 2 | air |  |
| 38 | 55.429 | 4.61 | 1.51742 / 52.4 | element 21 |
| 39 | -52.088 | 1.2 | 1.83481 / 42.7 | element 22 |
| 40 | 55.85 | 1.58 | air |  |
| 41 | 74.974 | 3.71 | 1.48749 / 70.2 | element 23 |
| 42 | -61.862 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | 6.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.81 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 400.02 | mm | 1.6 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.8 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 0.79 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.30086), `ih_2` (calculated 5.63275): the printed height
  is that without distortion.
