# Zoom lens, 13 elements, 40.83 to 146.88 mm, f/4.08 to 5.71

- lens: US8331035B2/example-1
- source: US8331035B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.83 to 146.88
- f_number: 4.08 to 5.71
- half_field_deg: 15.47 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements with
spherical surfaces only. The focal length is 40.83 to 146.88 mm at f/4.08 to 5.71, with a half field
of 15.47 to 4.25 degrees. The table gives 3 positions.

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
| 1 | 40.83 | 4.08 | 15.47 | 0.9 | 18.58 | 13.14 | 17.31 |
| 2 | 77.45 | 4.39 | 8.015 | 34.28 | 6.32 | 13.5 | 19.89 |
| 3 | 146.88 | 5.71 | 4.245 | 54.07 | 3.4 | 2.55 | 46.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.709 | 5.5 | 1.48749 / 70.23 | element 1 |
| 2 | -109.414 | 2.1 | 1.84666 / 23.78 | element 2 |
| 3 | -222.855 | d3 | air |  |
| 4 | 60.135 | 1 | 1.63854 / 55.38 | element 3 |
| 5 | 15.437 | 2.57 | air |  |
| 6 | 16.558 | 1.91 | 1.84666 / 23.78 | element 4 |
| 7 | 24.721 | 2.31 | air |  |
| 8 | -38.326 | 1 | 1.651 / 56.16 | element 5 |
| 9 | 372.592 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 39.609 | 2.26 | 1.51633 / 64.14 | element 6 |
| 12 | -97.377 | 0.15 | air |  |
| 13 | 23.841 | 3.45 | 1.497 / 81.54 | element 7 |
| 14 | -44.087 | 1 | 1.91082 / 35.25 | element 8 |
| 15 | 236.915 | 11.18 | air |  |
| 16 | 39.347 | 1.09 | 1.801 / 34.97 | element 9 |
| 17 | 19.431 | 2.19 | air |  |
| 18 | -482.622 | 1.95 | 1.48749 / 70.23 | element 10 |
| 19 | -31.546 | 0.15 | air |  |
| 20 | 21.469 | 2.53 | 1.60311 / 60.64 | element 11 |
| 21 | 131.413 | d21 | air |  |
| 22 | -98.879 | 0.7 | 1.63387 / 23.38 | element 12 |
| 23 | -38.873 | 1 | 1.51633 / 64.14 | element 13 |
| 24 | 25.822 | d24 | air |  |
| 25 | infinity | 4.7 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.83 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 77.45 | mm | 0.31 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 146.88 | mm | 0.588 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
