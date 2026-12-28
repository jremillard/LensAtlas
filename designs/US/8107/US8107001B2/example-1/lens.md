# Zoom lens, 14 elements, 41 to 147.97 mm, f/3.51 to 4.39

- lens: US8107001B2/example-1
- source: US8107001B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41 to 147.97
- f_number: 3.51 to 4.39
- half_field_deg: 15.93 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 14 elements with spherical surfaces only. The focal
length is 41 to 147.97 mm at f/3.51 to 4.39, with a half field of 15.93 to 4.25 degrees. The table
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
| 1 | 41 | 3.51 | 15.925 | 4.47 | 29.87 | 14.67 | 40.53 | 0.53 |
| 2 | 81.24 | 3.95 | 7.785 | 27.3584 | 15.21 | 13.89 | 51.54 | 0.35 |
| 3 | 147.97 | 4.39 | 4.255 | 41.64 | 2 | 15.69 | 60.1 | 0.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.115 | 5.32 | 1.48749 / 70.23 | element 1 |
| 2 | -294.647 | 0.05 | air |  |
| 3 | 66.774 | 1.8 | 1.7552 / 27.53 | element 2 |
| 4 | 34.329 | 1.5 | 1.63387 / 23.38 | element 3 |
| 5 | 40.965 | 5.3 | 1.48749 / 70.23 | element 4 |
| 6 | 170.709 | d6 | air |  |
| 7 | -101.271 | 1 | 1.51742 / 52.43 | element 5 |
| 8 | 40.517 | 2.78 | air |  |
| 9 | -42.402 | 0.79 | 1.48749 / 70.23 | element 6 |
| 10 | 27.249 | 3.05 | 1.80518 / 25.46 | element 7 |
| 11 | -171.5 | 0.66 | air |  |
| 12 | -68.731 | 0.92 | 1.8061 / 33.27 | element 8 |
| 13 | 70.141 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 73.699 | 2.17 | 1.755 / 52.32 | element 9 |
| 16 | -193.105 | 0.02 | air |  |
| 17 | 36.479 | 4.32 | 1.51823 / 58.9 | element 10 |
| 18 | -37.139 | 2 | 1.80518 / 25.46 | element 11 |
| 19 | -154.4095 | d19 | air |  |
| 20 | 50.617 | 3 | 1.72342 / 37.99 | element 12 |
| 21 | 22.887 | 2.42 | air |  |
| 22 | -254.02 | 3 | 1.48749 / 70.44 | element 13 |
| 23 | -47.117 | 0.89 | air |  |
| 24 | 25.254 | 5.56 | 1.53172 / 48.84 | element 14 |
| 25 | 54.283 | d25 | air |  |
| 26 | infinity | 4.57 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.925 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 81.24 | mm | 0.325 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 147.97 | mm | 0.592 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
