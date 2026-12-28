# Zoom lens, 19 elements, 72.1 to 292 mm, f/4.48 to 5.87

- lens: US11175485B2/example-4
- source: US11175485B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.48 to 5.87
- half_field_deg: 16.97 to 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus, imaging
apparatus and method for manufacturing the zoom optical system". It has 19 elements with spherical
surfaces only. The focal length is 72.1 to 292 mm at f/4.48 to 5.87, with a half field of 16.97 to
4.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.48 | 16.97 | 5.892 | 30 | 2.212 | 21.306 | 39.121994 |
| 2 | 100 | 4.85 | 12.22 | 20.953 | 22.752 | 3.707 | 19.811 | 46.367984 |
| 3 | 292 | 5.87 | 4.21 | 61.502 | 2 | 3.9 | 19.618 | 67.118803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.5099 | 4.6 | 1.48749 / 70.32 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 101.8486 | 1.8 | 1.62004 / 36.4 | element 2 |
| 4 | 49.8873 | 7.2 | 1.497 / 81.61 | element 3 |
| 5 | 403.013 | d5 | air |  |
| 6 | 166.1577 | 1.7 | 1.6968 / 55.52 | element 4 |
| 7 | 31.1882 | 3.953 | air |  |
| 8 | 32.0256 | 5.5 | 1.78472 / 25.64 | element 5 |
| 9 | -139.5816 | 1.553 | air |  |
| 10 | -767.2482 | 1.3 | 1.7725 / 49.62 | element 6 |
| 11 | 33.9202 | 4.3 | air |  |
| 12 | -32.8351 | 1.2 | 1.85026 / 32.35 | element 7 |
| 13 | -256.2484 | d13 | air |  |
| 14 | 69.5902 | 1.2 | 1.801 / 34.92 | element 8 |
| 15 | 29.9877 | 5.9 | 1.64 / 60.19 | element 9 |
| 16 | -70.0411 | 1.5 | air |  |
| 17 | 36.2271 | 6 | 1.48749 / 70.32 | element 10 |
| 18 | -39.9358 | 1.3 | 1.8061 / 40.97 | element 11 |
| 19 | 820.8027 | 2.7 | air |  |
| 20 | infinity | 14.092 | air | stop |
| 21 | 427.1813 | 1.2 | 1.834 / 37.18 | element 12 |
| 22 | 31.7606 | 4.8 | 1.5168 / 63.88 | element 13 |
| 23 | -89.4727 | 0.2 | air |  |
| 24 | 73.5865 | 2.8 | 1.801 / 34.92 | element 14 |
| 25 | -110.0493 | d25 | air |  |
| 26 | -83.7398 | 2.2 | 1.80518 / 25.45 | element 15 |
| 27 | -42.9999 | 6.5 | air |  |
| 28 | -36.8594 | 1 | 1.7725 / 49.62 | element 16 |
| 29 | 73.0622 | d29 | air |  |
| 30 | -26.0662 | 1.4 | 1.62004 / 36.4 | element 17 |
| 31 | -40.4068 | 0.2 | air |  |
| 32 | 143.0444 | 3.035 | 1.67003 / 47.14 | element 18 |
| 33 | -220.8402 | 0.2 | air |  |
| 34 | 100.433 | 2.145 | 1.79002 / 47.32 | element 19 |
| 35 | 170.3325 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.12 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.97 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.37 | mm | 0.185 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.13 | mm | 0.269 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
