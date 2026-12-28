# Telephoto lens, 18 elements, 294.1 mm, f/4.08

- lens: US10107992B2/example-2
- source: US10107992B2
- example: Example 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.1
- f_number: 4.08
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements with spherical surfaces only. The focal length is 294.1 mm at
f/4.08, with a half field of 2.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.697 | 7.35 | 1.48749 / 70.23 | element 1 |
| 2 | 635.66 | 17 | air |  |
| 3 | 65.873 | 9.98 | 1.497 / 81.61 | element 2 |
| 4 | 168.604 | 22.65 | air |  |
| 5 | 83.128 | 3 | 1.834 / 37.16 | element 3 |
| 6 | 39.401 | 9.99 | 1.497 / 81.61 | element 4 |
| 7 | 247.375 | 0.2 | air |  |
| 8 | 47.092 | 9.09 | 1.437 / 95.1 | element 5 |
| 9 | -375.772 | 2.5 | 1.7725 / 49.6 | element 6 |
| 10 | 52.273 | 16.34 | air |  |
| 11 | 103.357 | 4.29 | 1.80518 / 25.46 | element 7 |
| 12 | 1037.201 | 4.13 | air |  |
| 13 | infinity | 20 | air | stop |
| 14 | 5156.932 | 2.54 | 1.85478 / 24.8 | element 8 |
| 15 | -52.053 | 0.9 | 1.713 / 53.87 | element 9 |
| 16 | 28.7 | 19.84 | air |  |
| 17 | 30.889 | 6.8 | 1.497 / 81.61 | element 10 |
| 18 | -37.936 | 1.5 | 1.85478 / 24.8 | element 11 |
| 19 | -60.988 | 3.1 | air |  |
| 20 | -230.987 | 3.79 | 1.85478 / 24.8 | element 12 |
| 21 | -27.89 | 1 | 1.6968 / 55.53 | element 13 |
| 22 | 34.148 | 3.37 | air |  |
| 23 | -44.563 | 1 | 1.58313 / 59.38 | element 14 |
| 24 | 32.47 | 3.42 | air |  |
| 25 | 43.045 | 9.01 | 1.64769 / 33.79 | element 15 |
| 26 | -22 | 1.6 | 1.92286 / 20.88 | element 16 |
| 27 | -88.862 | 1.5 | air |  |
| 28 | 72 | 8.75 | 1.5927 / 35.31 | element 17 |
| 29 | -26.858 | 1.7 | 1.92286 / 20.88 | element 18 |
| 30 | -40.716 | 29.05 | air |  |
| 31 | infinity | 4 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.1 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.115 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
