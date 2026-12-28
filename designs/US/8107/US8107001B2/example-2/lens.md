# Zoom lens, 14 elements, 32.68 to 150.38 mm, f/3.39 to 4.21

- lens: US8107001B2/example-2
- source: US8107001B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.68 to 150.38
- f_number: 3.39 to 4.21
- half_field_deg: 20.2 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 14 elements with spherical surfaces only. The focal
length is 32.68 to 150.38 mm at f/3.39 to 4.21, with a half field of 20.2 to 4.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.68 | 3.39 | 20.205 | 1.19 | 29.87 | 14.67 | 40.53 | 0.52 |
| 2 | 77.68 | 3.79 | 8.14 | 22.72 | 15.21 | 13.89 | 51.54 | 0.47 |
| 3 | 150.38 | 4.21 | 4.195 | 32.28 | 2 | 15.69 | 60.1 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.42 | 5.72 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | 0.05 | air |  |
| 3 | 54.156 | 1.8 | 1.7552 / 27.53 | element 2 |
| 4 | 29.434 | 1.5 | 1.63387 / 23.38 | element 3 |
| 5 | 33.569 | 8.99 | 1.48749 / 70.23 | element 4 |
| 6 | 1728.235 | d6 | air |  |
| 7 | -71.336 | 0.99 | 1.57135 / 52.95 | element 5 |
| 8 | 20.058 | 3.38 | air |  |
| 9 | -37.416 | 1.5 | 1.48749 / 70.23 | element 6 |
| 10 | 21.53 | 3.72 | 1.80518 / 25.46 | element 7 |
| 11 | infinity | 0.95 | air |  |
| 12 | -59.647 | 1.19 | 1.8061 / 33.27 | element 8 |
| 13 | 583.809 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 60.888 | 2.32 | 1.755 / 52.32 | element 9 |
| 16 | -226.953 | 0.01 | air |  |
| 17 | 28.226 | 5.6739 | 1.48749 / 70.23 | element 10 |
| 18 | -41.749 | 2 | 1.80518 / 25.46 | element 11 |
| 19 | -2329.704 | d19 | air |  |
| 20 | 42.094 | 3 | 1.72342 / 37.99 | element 12 |
| 21 | 18.874 | 2.42 | air |  |
| 22 | -466.692 | 3 | 1.48749 / 70.44 | element 13 |
| 23 | -65.602 | 0.88 | air |  |
| 24 | 23.286 | 5.56 | 1.53172 / 48.84 | element 14 |
| 25 | 162.961 | d25 | air |  |
| 26 | infinity | 4.57 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.68 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 20.205 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 77.68 | mm | 0.311 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 150.38 | mm | 0.602 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
