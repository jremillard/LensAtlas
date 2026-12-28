# Zoom lens, 21 elements, 8 to 127.35 mm, f/1.9 to 2.05

- lens: US8179609B2/embodiment-12
- source: US8179609B2
- example: Numerical Embodiment 12, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 127.35
- f_number: 1.9 to 2.05
- half_field_deg: 34.51 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements with spherical surfaces only. The focal length is 8 to
127.35 mm at f/1.9 to 2.05, with a half field of 34.51 to 2.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d17 | d20 | d22 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.9 | 34.51 | 0.56 | 54.09 | 13.45 | 13.95 | 6.998652 |
| 2 | 10.25 | 1.89 | 28.23 | 6.73 | 35.2 | 16.34 | 23.78 | 6.986352 |
| 3 | 127.35 | 2.05 | 2.47 | 46.73 | 7.88 | 8.51 | 18.93 | 6.965237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -163.326 | 2.3 | 1.7552 / 27.5 | element 1 |
| 2 | 135.188 | 8.1 | air |  |
| 3 | 354.309 | 11.41 | 1.43875 / 94.9 | element 2 |
| 4 | -133.684 | 0.4 | air |  |
| 5 | 253.11 | 8.8 | 1.43387 / 95.1 | element 3 |
| 6 | -193.587 | 10.02 | air |  |
| 7 | 118.587 | 10.94 | 1.5924 / 68.3 | element 4 |
| 8 | -228.593 | 0.15 | air |  |
| 9 | 54.147 | 6.27 | 1.755 / 52.3 | element 5 |
| 10 | 91.651 | d10 | air |  |
| 11 | 48.328 | 1 | 1.883 / 40.8 | element 6 |
| 12 | 14.954 | 8.78 | air |  |
| 13 | -60.438 | 7.62 | 1.80809 / 22.8 | element 7 |
| 14 | -13.587 | 0.75 | 1.883 / 40.8 | element 8 |
| 15 | 70.376 | 0.18 | air |  |
| 16 | 27.454 | 2.37 | 1.6668 / 33 | element 9 |
| 17 | 53.13 | d17 | air |  |
| 18 | -48.773 | 0.75 | 1.7432 / 49.3 | element 10 |
| 19 | 41.859 | 2.5 | 1.84649 / 23.9 | element 11 |
| 20 | 150.75 | d20 | air |  |
| 21 | 101.812 | 4.01 | 1.7725 / 49.6 | element 12 |
| 22 | -84.362 | d22 | air |  |
| 23 | infinity | 1.5 | air | stop |
| 24 | 76.376 | 3.97 | 1.53172 / 48.8 | element 13 |
| 25 | -184.227 | 0.4 | air |  |
| 26 | 137.843 | 6.39 | 1.48749 / 70.2 | element 14 |
| 27 | -33.92 | 1 | 1.883 / 40.8 | element 15 |
| 28 | -179.819 | 36 | air |  |
| 29 | -776.735 | 4.19 | 1.48749 / 70.2 | element 16 |
| 30 | -37.38 | 4.83 | air |  |
| 31 | -88.291 | 1 | 1.83489 / 42.6 | element 17 |
| 32 | 20.098 | 8.24 | 1.48749 / 70.2 | element 18 |
| 33 | -61.065 | 0.15 | air |  |
| 34 | 51.078 | 6.5 | 1.497 / 81.5 | element 19 |
| 35 | -29.677 | 1 | 1.883 / 40.8 | element 20 |
| 36 | -51610.863 | 0.29 | air |  |
| 37 | 43.139 | 6.1 | 1.57501 / 41.5 | element 21 |
| 38 | -40.441 | 4.5 | air |  |
| 39 | infinity | 33 | 1.60859 / 46.4 |  |
| 40 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 10.25 | mm | 0.041 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.23 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 127.35 | mm | 0.509 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7 | mm | 0.0637 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.47 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 5.19699): the printed height is that without distortion.
