# Zoom lens, 13 elements, 40.84 to 146.87 mm, f/4.08 to 5.71

- lens: US8331035B2/example-5
- source: US8331035B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.84 to 146.87
- f_number: 4.08 to 5.71
- half_field_deg: 15.44 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements with
spherical surfaces only. The focal length is 40.84 to 146.87 mm at f/4.08 to 5.71, with a half field
of 15.44 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 40.84 | 4.08 | 15.435 | 0.9 | 19 | 14.26 | 16.88 |
| 2 | 77.46 | 4.39 | 8 | 35.42 | 6.33 | 13.71 | 19.63 |
| 3 | 146.87 | 5.71 | 4.245 | 55.07 | 3.4 | 2.21 | 47.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.889 | 5.5 | 1.48749 / 70.23 | element 1 |
| 2 | -108.347 | 2.1 | 1.84666 / 23.78 | element 2 |
| 3 | -224.25 | d3 | air |  |
| 4 | 191.134 | 1 | 1.63854 / 55.38 | element 3 |
| 5 | 17.569 | 3.56 | air |  |
| 6 | 19.477 | 2.26 | 1.80518 / 25.42 | element 4 |
| 7 | 46.237 | 1.35 | air |  |
| 8 | -85.64 | 1 | 1.65844 / 50.88 | element 5 |
| 9 | 48.262 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 35.11 | 2.26 | 1.51633 / 64.14 | element 6 |
| 12 | -125.366 | 0.15 | air |  |
| 13 | 22.227 | 3.55 | 1.497 / 81.54 | element 7 |
| 14 | -45.474 | 1 | 1.91082 / 35.25 | element 8 |
| 15 | 114.115 | 9.07 | air |  |
| 16 | 38.9 | 0.93 | 1.801 / 34.97 | element 9 |
| 17 | 19.453 | 2.92 | air |  |
| 18 | 132.785 | 2.41 | 1.48749 / 70.23 | element 10 |
| 19 | -29.064 | 0.15 | air |  |
| 20 | 22.121 | 2.08 | 1.60311 / 60.64 | element 11 |
| 21 | 57.375 | d21 | air |  |
| 22 | -112.103 | 0.7 | 1.634 / 22.88 | element 12 |
| 23 | -40.75 | 1 | 1.51823 / 58.9 | element 13 |
| 24 | 25.508 | d24 | air |  |
| 25 | infinity | 4.7 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.84 | mm | 0.163 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 77.46 | mm | 0.31 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 146.87 | mm | 0.587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
