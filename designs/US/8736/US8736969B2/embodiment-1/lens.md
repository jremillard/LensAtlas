# Zoom lens, 23 elements, 10 to 399.99 mm, f/2.2 to 3.8

- lens: US8736969B2/embodiment-1
- source: US8736969B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 399.99
- f_number: 2.2 to 3.8
- half_field_deg: 28.81 to 0.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 10 to
399.99 mm at f/2.2 to 3.8, with a half field of 28.81 to 0.79 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.2 | 28.81 | 0.63 | 94.99 | 27.08 | 0.1 |
| 2 | 399.99 | 3.8 | 0.79 | 91.94 | 16.82 | 1.96 | 12.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1166.816 | 3 | 1.83481 / 42.7 | element 1 |
| 2 | 166.342 | 0.83 | air |  |
| 3 | 170.369 | 15.49 | 1.43387 / 95.1 | element 2 |
| 4 | -292.041 | 6.9 | air |  |
| 5 | 173.555 | 13.91 | 1.43387 / 95.1 | element 3 |
| 6 | -514.293 | 0.2 | air |  |
| 7 | 126.682 | 12.64 | 1.43387 / 95.1 | element 4 |
| 8 | 1169.451 | 0.2 | air |  |
| 9 | 93.913 | 10.85 | 1.43387 / 95.1 | element 5 |
| 10 | 222.567 | d10 | air |  |
| 11 | 192.986 | 1 | 1.883 / 40.8 | element 6 |
| 12 | 27.675 | 6.82 | air |  |
| 13 | -47.818 | 0.9 | 1.816 / 46.6 | element 7 |
| 14 | 55.821 | 2.07 | air |  |
| 15 | 90.02 | 5.71 | 1.80809 / 22.8 | element 8 |
| 16 | -46.847 | 0.28 | air |  |
| 17 | -66.47 | 1.1 | 1.816 / 46.6 | element 9 |
| 18 | -572.2 | d18 | air |  |
| 19 | -48.99 | 1.3 | 1.717 / 47.9 | element 10 |
| 20 | 41.188 | 3 | 1.84649 / 23.9 | element 11 |
| 21 | 236.835 | d21 | air |  |
| 22 | 270.872 | 5.11 | 1.62041 / 60.3 | element 12 |
| 23 | -53.865 | 0.1 | air |  |
| 24 | 205.65 | 4.22 | 1.51633 / 64.1 | element 13 |
| 25 | -86.017 | d25 | air |  |
| 26 | infinity | 1.52 | air | stop |
| 27 | 50.115 | 4.25 | 1.48749 / 70.2 | element 14 |
| 28 | 475.071 | 1.3 | 1.6398 / 34.5 | element 15 |
| 29 | 129.801 | 2.99 | air |  |
| 30 | 38.064 | 8.54 | 1.48749 / 70.2 | element 16 |
| 31 | -44.223 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 32.794 | 50 | air |  |
| 33 | -112.761 | 3.6 | 1.48749 / 70.2 | element 18 |
| 34 | -34.148 | 2 | air |  |
| 35 | 100.011 | 1.2 | 1.7859 / 44.2 | element 19 |
| 36 | 28.006 | 5.79 | 1.51742 / 52.4 | element 20 |
| 37 | -77.193 | 0.26 | air |  |
| 38 | 54.367 | 5.43 | 1.51742 / 52.4 | element 21 |
| 39 | -50.521 | 1.2 | 1.83481 / 42.7 | element 22 |
| 40 | 63.496 | 1.6 | air |  |
| 41 | 86.922 | 4.01 | 1.48749 / 70.2 | element 23 |
| 42 | -52.503 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | 7.88 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.88 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.81 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 399.99 | mm | 1.6 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.88 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 0.79 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.28603), `ih_2` (calculated 5.63108): the printed height
  is that without distortion.
