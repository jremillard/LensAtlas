# Camera lens, 14 elements, 107.27 mm, f/2.06

- lens: US10139600B2/example-2
- source: US10139600B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 107.27
- f_number: 2.06
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 107.27 mm at f/2.06, with a half field
of 15.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.3848 | 3.5384 | 1.95375 / 32.32 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 101.7009 | 5.4244 | 1.55032 / 75.5 | element 2 |
| 4 | -630.137 | 0.3749 | air |  |
| 5 | infinity | 1.7116 | 1.56732 / 42.82 | element 3 |
| 6 | 52.802 | 5.6122 | 1.883 / 39.22 | element 4 |
| 7 | 199.7038 | 1.4361 | air |  |
| 8 | infinity | 1.7023 | 1.60342 / 38.03 | element 5 |
| 9 | 28.8426 | 10.8019 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 5.934 | air |  |
| 11 | infinity | 4.5904 | air | stop |
| 12 | -327.2908 | 3.5884 | 1.84666 / 23.88 | element 7 |
| 13 | -56.2879 | 1.2056 | 1.788 / 47.37 | element 8 |
| 14 | 49.3882 | 17.8292 | air |  |
| 15 | -438.1328 | 5.2541 | 1.55032 / 75.5 | element 9 |
| 16 | -37.9595 | 1.5318 | 1.61293 / 37.01 | element 10 |
| 17 | -154.6615 | 0.1 | air |  |
| 18 | 48.3799 | 10.1945 | 1.59282 / 68.62 | element 11 |
| 19 | -77.7556 | 1.8396 | 1.7847 / 26.29 | element 12 |
| 20 | 77.7556 | 9.6988 | air |  |
| 21 | 114.3439 | 6.4986 | 2.001 / 29.13 | element 13 |
| 22 | -92.072 | 19.3196 | air |  |
| 23 | -38.6067 | 1.5176 | 1.5168 / 64.2 | element 14 |
| 24 | -155.0998 | 23.7721 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0212 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.27 | mm | 0.429 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.9 | mm | 0.108 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
