# Camera lens, 14 elements, 1 mm, f/2.1

- lens: US9164261B2/example-2
- source: US9164261B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging apparatus".
It has 14 elements with spherical surfaces only. The focal length is 1 mm at f/2.1, with a half
field of 44.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.622146 | 0.403 | 1.51633 / 64.14 | element 1 |
| 2 | 25.029559 | 0.0084 | air |  |
| 3 | 2.630475 | 0.1019 | 1.85026 / 32.27 | element 2 |
| 4 | 1.233731 | 0.3431 | air |  |
| 5 | 3.194344 | 0.0805 | 1.84666 / 23.78 | element 3 |
| 6 | 1.326958 | 0.3979 | air |  |
| 7 | -3.93882 | 0.0795 | 1.62041 / 60.29 | element 4 |
| 8 | 2.318824 | 0.191 | air |  |
| 9 | 3.459006 | 1.5999 | 1.68893 / 31.07 | element 5 |
| 10 | -3.564142 | 0.0057 | air |  |
| 11 | 2.89562 | 1.0725 | 1.51633 / 64.14 | element 6 |
| 12 | 166.167256 | 0.1866 | air |  |
| 13 | infinity | 0.2682 | air | stop |
| 14 | -1.317196 | 0.0881 | 1.804 / 46.57 | element 7 |
| 15 | 1.958414 | 0.3748 | 1.62004 / 36.26 | element 8 |
| 16 | -1.621444 | 0.0107 | air |  |
| 17 | 2.272425 | 0.3561 | 1.497 / 81.54 | element 9 |
| 18 | -2.082538 | 0.2427 | air |  |
| 19 | 1.460255 | 0.3969 | 1.497 / 81.54 | element 10 |
| 20 | -1.953801 | 0.0563 | 1.834 / 37.16 | element 11 |
| 21 | -7.637814 | 0.1178 | air |  |
| 22 | 2.109841 | 0.0634 | 1.80518 / 25.42 | element 12 |
| 23 | 0.987146 | 0.1874 | air |  |
| 24 | 1.656203 | 0.5556 | 1.58913 / 61.14 | element 13 |
| 25 | -1.120389 | 0.0633 | 1.8044 / 39.59 | element 14 |
| 26 | 30.296732 | 0.2682 | air |  |
| 27 | infinity | 0.1234 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.9933 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
