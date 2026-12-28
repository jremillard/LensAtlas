# Telephoto lens, 18 elements, 293.993 mm, f/4.08

- lens: US9519124B2/example-1
- source: US9519124B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.993
- f_number: 4.08
- half_field_deg: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 18 elements with spherical surfaces only. The focal length
is 293.993 mm at f/4.08, with a half field of 2.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 241.758 | 5.3 | 1.48749 / 70.23 | element 1 |
| 2 | -3746.87 | 25.034 | air |  |
| 3 | 65 | 11 | 1.48749 / 70.23 | element 2 |
| 4 | 529.987 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 213.282 | 31.856 | air |  |
| 6 | 68.733 | 2 | 1.8044 / 39.59 | element 4 |
| 7 | 38.014 | 9.2 | 1.43875 / 94.93 | element 5 |
| 8 | 307.127 | 1 | air |  |
| 9 | 43.349 | 8.5 | 1.43875 / 94.93 | element 6 |
| 10 | -147.947 | 2 | 1.7725 / 49.6 | element 7 |
| 11 | 56.68 | 10.8 | air |  |
| 12 | 409.022 | 3.3 | 1.8 / 29.84 | element 8 |
| 13 | -220.992 | 10.5 | air |  |
| 14 | infinity | 7.808 | air | stop |
| 15 | 396.841 | 2.6 | 1.834 / 37.16 | element 9 |
| 16 | -49.446 | 0.1 | air |  |
| 17 | -49.446 | 0.9 | 1.755 / 52.32 | element 10 |
| 18 | 29.894 | 20.787 | air |  |
| 19 | 24.865 | 1 | 1.84666 / 23.78 | element 11 |
| 20 | 20.648 | 4.9 | 1.53996 / 59.46 | element 12 |
| 21 | 137.167 | 3 | air |  |
| 22 | 68.026 | 3.3 | 1.84666 / 23.78 | element 13 |
| 23 | -55.162 | 0.1 | air |  |
| 24 | -55.162 | 0.9 | 1.7725 / 49.6 | element 14 |
| 25 | 21.512 | 3.593 | air |  |
| 26 | -45.346 | 0.8 | 1.72916 / 54.68 | element 15 |
| 27 | 87.853 | 3.3 | air |  |
| 28 | 40.342 | 5.5 | 1.6398 / 34.46 | element 16 |
| 29 | -67.272 | 2.048 | air |  |
| 30 | 43.416 | 7 | 1.53172 / 48.84 | element 17 |
| 31 | -27.576 | 1.5 | 1.84666 / 23.78 | element 18 |
| 32 | -220.717 | 35.353203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.993 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 35.346 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.2 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.2188): the printed height is that without distortion.
