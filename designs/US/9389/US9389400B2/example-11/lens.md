# Camera lens, 24 elements, 51.511 mm, f/2.88

- lens: US9389400B2/example-11
- source: US9389400B2
- example: Example 11, TABLE-US-00031 in text.md
- type: camera lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.511
- f_number: 2.88
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 24
elements with spherical surfaces only. The focal length is 51.511 mm at f/2.88, with a half field of
15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.37474 | 2.39 | 1.801 / 34.97 | element 1 |
| 2 | 69.14868 | 7.85 | 1.497 / 81.54 | element 2 |
| 3 | -481.66507 | 0.2 | air |  |
| 4 | 60.15068 | 7.5 | 1.43875 / 94.94 | element 3 |
| 5 | 1142.76498 | 0.2 | air |  |
| 6 | 76.86117 | 4.5 | 1.497 / 81.54 | element 4 |
| 7 | 187.53228 | 1.697 | air |  |
| 8 | 111.60159 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -39.89381 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 24.07077 | 4.98 | air |  |
| 11 | -64.7523 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 24.25512 | 5.408 | 1.84661 / 23.88 | element 8 |
| 13 | 94.37171 | 2.799 | air |  |
| 14 | -28.39083 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 193.35819 | 10.593 | air |  |
| 16 | -2763.02905 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -42.42344 | 0.1 | air |  |
| 18 | 118.96564 | 4.31 | 1.59282 / 68.62 | element 11 |
| 19 | -37.94715 | 1.15 | 1.84666 / 23.78 | element 12 |
| 20 | -229.69252 | 7.412 | air |  |
| 21 | 389.16162 | 2.2 | 1.68893 / 31.07 | element 13 |
| 22 | -215.34129 | 21.36 | air |  |
| 23 | infinity | 1.3 | air | stop |
| 24 | 27.53581 | 7.001 | 1.497 / 81.54 | element 14 |
| 25 | -57.95147 | 0.15 | air |  |
| 26 | 36.50795 | 2.55 | 1.65412 / 39.68 | element 15 |
| 27 | 105.69164 | 1.61 | air |  |
| 28 | -54.28866 | 1.21 | 1.90366 / 31.31 | element 16 |
| 29 | 22.84035 | 6.968 | 1.497 / 81.54 | element 17 |
| 30 | -80.66013 | 2.5 | air |  |
| 31 | 381.31349 | 3.771 | 1.80518 / 25.42 | element 18 |
| 32 | -25.25989 | 0.95 | 1.58913 / 61.13 | element 19 |
| 33 | 39.74943 | 3.501 | air |  |
| 34 | -39.07424 | 1.05 | 1.801 / 34.97 | element 20 |
| 35 | 67.59646 | 4.073 | air |  |
| 36 | 53.40416 | 5.837 | 1.8 / 29.84 | element 21 |
| 37 | -38.04851 | 4.001 | air |  |
| 38 | 47.49724 | 6.893 | 1.48749 / 70.24 | element 22 |
| 39 | -27.13146 | 1.31 | 1.80518 / 25.42 | element 23 |
| 40 | -85.37597 | 3.001 | air |  |
| 41 | -29.19153 | 1.31 | 1.91082 / 35.25 | element 24 |
| 42 | -47.66122 | 25.665 | air |  |
| 43 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 44 | infinity | 1.998829 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.511 | mm | 0.206 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
