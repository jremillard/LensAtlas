# Telephoto lens, 18 elements, 294 mm, f/4.08

- lens: US10107992B2/example-5
- source: US10107992B2
- example: Example 5, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.08
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements with spherical surfaces only. The focal length is 294 mm at
f/4.08, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 6.3 | 1.48749 / 70.23 | element 1 |
| 2 | 185.738 | 30.22 | air |  |
| 3 | 65.495 | 8.86 | 1.497 / 81.61 | element 2 |
| 4 | 182.775 | 31.49 | air |  |
| 5 | 102.065 | 3 | 1.834 / 37.16 | element 3 |
| 6 | 35.358 | 9.46 | 1.497 / 81.61 | element 4 |
| 7 | 353.069 | 3.03 | air |  |
| 8 | 50.366 | 8.26 | 1.437 / 95.1 | element 5 |
| 9 | -127.828 | 2.6 | 1.7725 / 49.6 | element 6 |
| 10 | 68.292 | 3.78 | air |  |
| 11 | 60.689 | 4.19 | 1.80518 / 25.46 | element 7 |
| 12 | 184.94 | 3.74 | air |  |
| 13 | infinity | 21.85 | air | stop |
| 14 | 3189.272 | 1.86 | 1.84666 / 23.78 | element 8 |
| 15 | -102.991 | 1 | 1.7725 / 49.6 | element 9 |
| 16 | 33.769 | 22 | air |  |
| 17 | 36.244 | 1.5 | 1.84666 / 23.78 | element 10 |
| 18 | 25.239 | 5.84 | 1.497 / 81.61 | element 11 |
| 19 | -65.798 | 3.29 | air |  |
| 20 | -231.178 | 3.35 | 1.80518 / 25.46 | element 12 |
| 21 | -26.952 | 1 | 1.6968 / 55.53 | element 13 |
| 22 | 25.434 | 3.38 | air |  |
| 23 | -44.292 | 1 | 1.58313 / 59.38 | element 14 |
| 24 | 58.276 | 3.3 | air |  |
| 25 | 47.386 | 6.21 | 1.64769 / 33.79 | element 15 |
| 26 | -44.237 | 1.5 | 1.92286 / 18.9 | element 16 |
| 27 | -72.107 | 1.11 | air |  |
| 28 | 55.076 | 9 | 1.69895 / 30.13 | element 17 |
| 29 | -30.98 | 1.5 | 1.92286 / 18.9 | element 18 |
| 30 | -100.926 | 29.84 | air |  |
| 31 | infinity | 4 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.105 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
