# Camera lens, 24 elements, 51.519 mm, f/2.87

- lens: US9389400B2/example-10
- source: US9389400B2
- example: Example 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.519
- f_number: 2.87
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 24
elements with spherical surfaces only. The focal length is 51.519 mm at f/2.87, with a half field of
15.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.183 | 2.39 | 1.801 / 34.97 | element 1 |
| 2 | 77.37033 | 7.85 | 1.43875 / 94.94 | element 2 |
| 3 | -468.12933 | 0.2 | air |  |
| 4 | 68.18946 | 6.6 | 1.43875 / 94.94 | element 3 |
| 5 | 665.76128 | 0.2 | air |  |
| 6 | 75.70042 | 4.95 | 1.497 / 81.54 | element 4 |
| 7 | 318.83987 | 1.279 | air |  |
| 8 | 97.24407 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -43.72645 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 24.36854 | 5.706 | air |  |
| 11 | -73.08228 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 25.31089 | 4.204 | 1.84661 / 23.88 | element 8 |
| 13 | 107.97061 | 2.799 | air |  |
| 14 | -30.56048 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 253.08206 | 11.721 | air |  |
| 16 | -16125.23228 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -40.12049 | 0.1 | air |  |
| 18 | 80.78359 | 4.31 | 1.59282 / 68.62 | element 11 |
| 19 | -40.99835 | 1.15 | 1.84666 / 23.78 | element 12 |
| 20 | -145.20798 | 7.757 | air |  |
| 21 | -92.18977 | 1.5 | 1.8 / 29.84 | element 13 |
| 22 | -254.53436 | 23.835 | air |  |
| 23 | infinity | 1.3 | air | stop |
| 24 | 27.68095 | 7.001 | 1.497 / 81.54 | element 14 |
| 25 | -56.35341 | 0.15 | air |  |
| 26 | 32.42093 | 2.55 | 1.65412 / 39.68 | element 15 |
| 27 | 119.28847 | 1.61 | air |  |
| 28 | -55.80214 | 1.21 | 1.90366 / 31.31 | element 16 |
| 29 | 23.16845 | 6.126 | 1.497 / 81.54 | element 17 |
| 30 | -90.54469 | 2.5 | air |  |
| 31 | 590.71987 | 3.771 | 1.80518 / 25.42 | element 18 |
| 32 | -24.23391 | 0.95 | 1.58913 / 61.13 | element 19 |
| 33 | 37.50164 | 3.358 | air |  |
| 34 | -43.90672 | 1.05 | 1.801 / 34.97 | element 20 |
| 35 | 57.93149 | 4.715 | air |  |
| 36 | 51.33459 | 5.893 | 1.8 / 29.84 | element 21 |
| 37 | -38.45068 | 1.953 | air |  |
| 38 | 50.11025 | 7.136 | 1.48749 / 70.24 | element 22 |
| 39 | -28.43175 | 1.31 | 1.80518 / 25.42 | element 23 |
| 40 | -83.91857 | 4.329 | air |  |
| 41 | -26.9901 | 1.31 | 1.91082 / 35.25 | element 24 |
| 42 | -47.11637 | 24.016 | air |  |
| 43 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 44 | infinity | 1.997111 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.519 | mm | 0.206 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
