# Zoom lens, 23 elements, 10.5 to 388.15 mm, f/2 to 3.67

- lens: US8179609B2/embodiment-13
- source: US8179609B2
- example: Numerical Embodiment 13, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 388.15
- f_number: 2 to 3.67
- half_field_deg: 27.65 to 0.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 10.5 to
388.15 mm at f/2 to 3.67, with a half field of 27.65 to 0.81 degrees. The table gives 3 positions.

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
| 1 | 10.5 | 2 | 27.65 | 1.19 | 132.74 | 11.13 | 17.52 | 10.001991 |
| 2 | 63.13 | 2 | 4.98 | 92.71 | 20.96 | 23.55 | 25.37 | 10.001141 |
| 3 | 388.15 | 3.67 | 0.81 | 128.7 | 7.58 | 1.41 | 24.89 | 10.047738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2652.061 | 3 | 1.8061 / 40.9 | element 1 |
| 2 | 204.831 | 1.05 | air |  |
| 3 | 197.497 | 15.28 | 1.43387 / 95.1 | element 2 |
| 4 | -271.18 | 1.25 | air |  |
| 5 | 208.026 | 10.98 | 1.43387 / 95.1 | element 3 |
| 6 | -761.727 | 0.2 | air |  |
| 7 | 131.175 | 8.25 | 1.43387 / 95.1 | element 4 |
| 8 | 313.243 | 0.2 | air |  |
| 9 | 102.231 | 4.95 | 1.43387 / 95.1 | element 5 |
| 10 | 131.368 | d10 | air |  |
| 11 | 192.381 | 1.5 | 1.883 / 40.8 | element 6 |
| 12 | 21.509 | 9.38 | air |  |
| 13 | -49.445 | 1.5 | 1.816 / 46.6 | element 7 |
| 14 | -305.945 | 0.7 | air |  |
| 15 | 39.516 | 6.67 | 1.80809 / 22.8 | element 8 |
| 16 | -435.042 | 0.41 | air |  |
| 17 | 248.9 | 1.5 | 1.816 / 46.6 | element 9 |
| 18 | 60.878 | d18 | air |  |
| 19 | -51.193 | 1.3 | 1.717 / 47.9 | element 10 |
| 20 | 51.947 | 2.99 | 1.84649 / 23.9 | element 11 |
| 21 | 344.246 | d21 | air |  |
| 22 | 322.535 | 5.17 | 1.60738 / 56.8 | element 12 |
| 23 | -71.155 | 0.15 | air |  |
| 24 | 59.01 | 7.81 | 1.51823 / 58.9 | element 13 |
| 25 | -79.696 | 0.35 | air |  |
| 26 | 46.164 | 9.05 | 1.48749 / 70.2 | element 14 |
| 27 | -51.986 | 1.5 | 1.834 / 37.2 | element 15 |
| 28 | 72.123 | d28 | air |  |
| 29 | infinity | 2 | air | stop |
| 30 | 133.53 | 4.73 | 1.48749 / 70.2 | element 16 |
| 31 | -55.172 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 126.627 | 42.46 | air |  |
| 33 | -302.336 | 5 | 1.51742 / 52.4 | element 18 |
| 34 | -38.361 | 0.15 | air |  |
| 35 | 537.796 | 1.5 | 1.7725 / 49.6 | element 19 |
| 36 | 110 | 4.92 | 1.51742 / 52.4 | element 20 |
| 37 | -98.222 | 0.4 | air |  |
| 38 | 71.291 | 7.55 | 1.51742 / 52.4 | element 21 |
| 39 | -34.196 | 1.5 | 1.883 / 40.8 | element 22 |
| 40 | 174.577 | 0.14 | air |  |
| 41 | 28.85 | 5.44 | 1.48749 / 70.2 | element 23 |
| 42 | 95.804 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.01 | mm | 0.04 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.65 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.98 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 388.15 | mm | 1.55 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.01 | mm | 0.194 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.81 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.36284), `ih_2` (calculated 5.66437): the printed height
  is that without distortion.
