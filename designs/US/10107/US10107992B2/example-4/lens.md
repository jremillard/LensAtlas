# Telephoto lens, 17 elements, 291 mm, f/4.08

- lens: US10107992B2/example-4
- source: US10107992B2
- example: Example 4, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291
- f_number: 4.08
- half_field_deg: 2.13
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 17 elements with spherical surfaces only. The focal length is 291 mm at
f/4.08, with a half field of 2.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.042 | 10.54 | 1.48749 / 70.23 | element 1 |
| 2 | 355.169 | 45.98 | air |  |
| 3 | 117.315 | 3.2 | 1.734 / 51.47 | element 2 |
| 4 | 50.625 | 9.17 | 1.43875 / 94.93 | element 3 |
| 5 | 436.317 | 1 | air |  |
| 6 | 62.921 | 10.37 | 1.43875 / 94.93 | element 4 |
| 7 | -126.963 | 3.06 | 1.8061 / 40.92 | element 5 |
| 8 | 220.101 | 23.97 | air |  |
| 9 | 77.092 | 2.61 | 1.734 / 51.47 | element 6 |
| 10 | 39.084 | 7.18 | 1.54814 / 45.79 | element 7 |
| 11 | -608.54 | 3.53 | air |  |
| 12 | infinity | 20.3 | air | stop |
| 13 | 785.048 | 2.1 | 1.8081 / 22.76 | element 8 |
| 14 | -97.884 | 0.8 | 1.713 / 53.87 | element 9 |
| 15 | 30.77 | 23.99 | air |  |
| 16 | 35.022 | 5.52 | 1.43875 / 94.93 | element 10 |
| 17 | -88.54 | 3.94 | air |  |
| 18 | 272.276 | 2.45 | 1.92286 / 20.88 | element 11 |
| 19 | -57.482 | 0.9 | 1.618 / 63.4 | element 12 |
| 20 | 22.993 | 3.96 | air |  |
| 21 | -35.578 | 0.9 | 1.6968 / 55.53 | element 13 |
| 22 | 47.71 | 3.28 | air |  |
| 23 | 55.325 | 8.11 | 1.74951 / 35.33 | element 14 |
| 24 | -23.482 | 1.8 | 1.92286 / 20.88 | element 15 |
| 25 | -79.458 | 0.3 | air |  |
| 26 | 55.293 | 8.49 | 1.59551 / 39.24 | element 16 |
| 27 | -27.707 | 2.3 | 1.92286 / 20.88 | element 17 |
| 28 | -47.799 | 29.45 | air |  |
| 29 | infinity | 4 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291 | mm | 1.16 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.135 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
