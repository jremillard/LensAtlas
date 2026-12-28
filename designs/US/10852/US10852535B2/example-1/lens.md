# Telephoto lens, 16 elements, 242.52 mm, f/4.12

- lens: US10852535B2/example-1
- source: US10852535B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 242.52
- f_number: 4.12
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It
has 16 elements with spherical surfaces only. The focal length is 242.52 mm at f/4.12, with a half
field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 436.2065 | 4.3542 | 1.48749 / 70.24 | element 1 |
| 2 | -436.2065 | 0.2438 | air |  |
| 3 | 90.3149 | 9.1985 | 1.497 / 81.54 | element 2 |
| 4 | -303.039 | 1.9496 | 1.6516 / 58.62 | element 3 |
| 5 | 192.7307 | 1.3619 | air |  |
| 6 | 53.259 | 2.0706 | 1.51742 / 52.43 | element 4 |
| 7 | 35.0424 | 10.6348 | 1.497 / 81.54 | element 5 |
| 8 | 103.2588 | 10.1387 | air |  |
| 9 | 58.2805 | 4.3382 | 1.90366 / 31.31 | element 6 |
| 10 | 125.5233 | 1.9418 | 1.8061 / 40.93 | element 7 |
| 11 | 35.6304 | 16.9295 | air |  |
| 12 | 42.8907 | 2.2673 | 1.56732 / 42.82 | element 8 |
| 13 | 30.2253 | 6.884 | 1.43875 / 94.66 | element 9 |
| 14 | 438.6286 | 8.2402 | air |  |
| 15 | infinity | 3.6368 | air | stop |
| 16 | 357.1219 | 1.0199 | 1.8515 / 40.78 | element 10 |
| 17 | 50.003 | 3.1226 | air |  |
| 18 | -78.3563 | 0.958 | 1.72916 / 54.09 | element 11 |
| 19 | 35.9157 | 3.2645 | 1.84666 / 23.78 | element 12 |
| 20 | 118.8928 | 6.32 | air |  |
| 21 | 122.1512 | 2.6266 | 1.89286 / 20.36 | element 13 |
| 22 | 50.0834 | 8.2404 | 1.651 / 56.24 | element 14 |
| 23 | -108.8489 | 19.9574 | air |  |
| 24 | 135.4182 | 5.0025 | 1.62588 / 35.7 | element 15 |
| 25 | -95.7474 | 16.7689 | air |  |
| 26 | -108.9483 | 1.493 | 1.6993 / 51.11 | element 16 |
| 27 | -787.3933 | 62.97 | air |  |
| 28 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 29 | infinity | 5.8797 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 242.52 | mm | 0.97 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 70.96 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
