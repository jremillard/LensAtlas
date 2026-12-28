# Telephoto lens, 17 elements, 293.94 mm, f/4.08

- lens: US10107992B2/example-1
- source: US10107992B2
- example: Example 1, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.94
- f_number: 4.08
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 17 elements with spherical surfaces only. The focal length is 293.94 mm at
f/4.08, with a half field of 2.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.391 | 10.5 | 1.48749 / 70.23 | element 1 |
| 2 | 280.921 | 45.6 | air |  |
| 3 | 82.52 | 2.96 | 1.741 / 52.64 | element 2 |
| 4 | 47.128 | 9.79 | 1.437 / 95.1 | element 3 |
| 5 | 346.425 | 1.3 | air |  |
| 6 | 74.653 | 9.45 | 1.437 / 95.1 | element 4 |
| 7 | -119.184 | 2.38 | 1.8061 / 40.92 | element 5 |
| 8 | 164.514 | 28.52 | air |  |
| 9 | 77.016 | 1.9 | 1.7725 / 49.6 | element 6 |
| 10 | 41.957 | 7.34 | 1.54814 / 45.79 | element 7 |
| 11 | -263.942 | 3.95 | air |  |
| 12 | infinity | 20.3 | air | stop |
| 13 | 164.735 | 1.88 | 1.8081 / 22.76 | element 8 |
| 14 | -172.861 | 0.97 | 1.713 / 53.87 | element 9 |
| 15 | 26.686 | 24.21 | air |  |
| 16 | 30.684 | 3.61 | 1.497 / 81.61 | element 10 |
| 17 | 529.265 | 3.3 | air |  |
| 18 | 182.862 | 3.25 | 1.8081 / 22.76 | element 11 |
| 19 | -38.287 | 0.9 | 1.60311 / 60.64 | element 12 |
| 20 | 20.648 | 5.08 | air |  |
| 21 | -26.287 | 0.9 | 1.713 / 53.87 | element 13 |
| 22 | 124.505 | 2.28 | air |  |
| 23 | 60.842 | 8.12 | 1.58313 / 59.38 | element 14 |
| 24 | -24.754 | 1.8 | 1.92286 / 20.88 | element 15 |
| 25 | -40.288 | 0.29 | air |  |
| 26 | 112.212 | 9.46 | 1.72047 / 34.71 | element 16 |
| 27 | -22.904 | 1.8 | 1.92286 / 20.88 | element 17 |
| 28 | -44.272 | 31.75 | air |  |
| 29 | infinity | 4 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.94 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.115 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
