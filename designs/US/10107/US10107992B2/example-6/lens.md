# Telephoto lens, 19 elements, 294 mm, f/4.08

- lens: US10107992B2/example-6
- source: US10107992B2
- example: Example 6, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.08
- half_field_deg: 2.11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 19 elements with spherical surfaces only. The focal length is 294 mm at
f/4.08, with a half field of 2.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 8 | 1.48749 / 70.23 | element 1 |
| 2 | 190.479 | 30.5 | air |  |
| 3 | 275.922 | 4.66 | 1.497 / 81.54 | element 2 |
| 4 | 1341.851 | 26 | air |  |
| 5 | 96.636 | 3.2 | 1.83481 / 42.71 | element 3 |
| 6 | 58.2 | 9.57 | 1.497 / 81.54 | element 4 |
| 7 | 2218.64 | 0.2 | air |  |
| 8 | 76.585 | 9.39 | 1.43875 / 94.93 | element 5 |
| 9 | -156.187 | 2.6 | 1.755 / 52.32 | element 6 |
| 10 | 163.211 | 30.47 | air |  |
| 11 | 204.208 | 3 | 1.691 / 54.82 | element 7 |
| 12 | 53.155 | 6 | 1.57135 / 52.97 | element 8 |
| 13 | -239.111 | 2.68 | air |  |
| 14 | infinity | 21.85 | air | stop |
| 15 | 632.607 | 2.03 | 1.85478 / 24.8 | element 9 |
| 16 | -95.464 | 0.9 | 1.755 / 52.32 | element 10 |
| 17 | 34.618 | 22 | air |  |
| 18 | 29.238 | 1.85 | 1.85478 / 24.8 | element 11 |
| 19 | 22.213 | 6 | 1.48749 / 70.23 | element 12 |
| 20 | -96.295 | 3.1 | air |  |
| 21 | 100.398 | 3.18 | 1.85478 / 24.8 | element 13 |
| 22 | -45.43 | 0.9 | 1.72916 / 54.68 | element 14 |
| 23 | 24.049 | 3.79 | air |  |
| 24 | -34.481 | 0.9 | 1.6968 / 55.53 | element 15 |
| 25 | 46.16 | 3.3 | air |  |
| 26 | 57.204 | 6.85 | 1.603 / 65.44 | element 16 |
| 27 | -28.719 | 1.6 | 1.834 / 37.16 | element 17 |
| 28 | -56.678 | 0.64 | air |  |
| 29 | 48.06 | 10 | 1.6134 / 44.27 | element 18 |
| 30 | -24.953 | 1.5 | 1.69895 / 30.13 | element 19 |
| 31 | -83.25 | 26.79 | air |  |
| 32 | infinity | 4 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.11 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
