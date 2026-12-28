# Telephoto lens, 17 elements, 392 mm, f/2.9

- lens: US11428910B2/example-1
- source: US11428910B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.9
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Converter lens, interchangeable lens,
and image-capturing apparatus". It has 17 elements with spherical surfaces only. The focal length is
392 mm at f/2.9, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.291 | 15.31 | 1.59522 / 67.74 | element 1 |
| 2 | 497.553 | 135.95 | air |  |
| 3 | 93.917 | 15.46 | 1.437 / 95.1 | element 2 |
| 4 | -169.659 | 1.5 | 1.8061 / 33.27 | element 3 |
| 5 | 85.058 | 2.78 | air |  |
| 6 | 81.98 | 11.17 | 1.437 / 95.1 | element 4 |
| 7 | infinity | 30.12 | air |  |
| 8 | 64.7 | 7.23 | 1.89286 / 20.36 | element 5 |
| 9 | 117.746 | 0.2 | air |  |
| 10 | 53.244 | 2 | 1.834 / 37.16 | element 6 |
| 11 | 34.348 | 8.98 | 1.437 / 95.1 | element 7 |
| 12 | 71.295 | 7.95 | air |  |
| 13 | infinity | 5 | air | stop |
| 14 | -424.241 | 1.6 | 1.618 / 63.4 | element 8 |
| 15 | 56.377 | 38.46 | air |  |
| 16 | 192.506 | 1.4 | 1.89286 / 20.36 | element 9 |
| 17 | 120.766 | 4.96 | 1.51742 / 52.43 | element 10 |
| 18 | -71.885 | 1 | air |  |
| 19 | 61.529 | 4.26 | 1.8061 / 33.27 | element 11 |
| 20 | -244.681 | 1.2 | 1.53775 / 74.7 | element 12 |
| 21 | 29.916 | 6.46 | air |  |
| 22 | -88.814 | 1.2 | 1.72916 / 54.68 | element 13 |
| 23 | 62.251 | 2.54 | air |  |
| 24 | 94.888 | 4 | 1.65412 / 39.68 | element 14 |
| 25 | -343.957 | 6.25 | air |  |
| 26 | 45.503 | 9.29 | 1.64769 / 33.79 | element 15 |
| 27 | -81.9 | 1.7 | 1.8081 / 22.76 | element 16 |
| 28 | 81.305 | 6.55 | air |  |
| 29 | 64.484 | 5.47 | 1.56732 / 42.82 | element 17 |
| 30 | 294.428 | 39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.16 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
