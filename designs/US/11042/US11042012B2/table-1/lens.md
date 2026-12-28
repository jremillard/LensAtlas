# Telephoto lens, 18 elements, 392 mm, f/2.9

- lens: US11042012B2/table-1
- source: US11042012B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 18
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

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 18 elements with spherical surfaces only. The focal length is 392 mm at
f/2.9, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.863 | 12.81 | 1.59522 / 67.7 | element 1 |
| 2 | 2382.509 | 111.8 | air |  |
| 3 | 102.362 | 15.74 | 1.437 / 95.1 | element 2 |
| 4 | -468.113 | 0 | air |  |
| 5 | -468.113 | 1.5 | 1.8061 / 33.3 | element 3 |
| 6 | 114.87 | 2.04 | air |  |
| 7 | 100.771 | 11.33 | 1.437 / 95.1 | element 4 |
| 8 | infinity | 16.95 | air |  |
| 9 | 82.389 | 5.78 | 1.89286 / 20.4 | element 5 |
| 10 | 140.543 | 0.2 | air |  |
| 11 | 73.987 | 2 | 1.834 / 37.2 | element 6 |
| 12 | 42.707 | 11.7 | 1.437 / 95.1 | element 7 |
| 13 | 117.076 | 7.33 | air |  |
| 14 | infinity | 5 | air | stop |
| 15 | 2203.612 | 1.6 | 1.618 / 63.4 | element 8 |
| 16 | 70.804 | 55.04 | air |  |
| 17 | 90.626 | 1.4 | 1.89286 / 20.4 | element 9 |
| 18 | 63.622 | 6.17 | 1.51742 / 52.4 | element 10 |
| 19 | -141.334 | 1 | air |  |
| 20 | 62.995 | 6.11 | 1.8061 / 33.3 | element 11 |
| 21 | -112.871 | 1.2 | 1.53775 / 74.7 | element 12 |
| 22 | 28.36 | 7.05 | air |  |
| 23 | -61.753 | 1.2 | 1.72916 / 54.7 | element 13 |
| 24 | 49.029 | 1.23 | air |  |
| 25 | 58.72 | 3.29 | 1.65412 / 39.7 | element 14 |
| 26 | 384.248 | 6.25 | air |  |
| 27 | 51.293 | 12.56 | 1.64769 / 33.8 | element 15 |
| 28 | -41.167 | 1.7 | 1.8081 / 22.8 | element 16 |
| 29 | -94.283 | 8 | air |  |
| 30 | -67.868 | 2 | 1.85025 / 30.1 | element 17 |
| 31 | 65.755 | 1 | air |  |
| 32 | 54.455 | 8.04 | 1.56732 / 42.8 | element 18 |
| 33 | -98.899 | 31.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 31.015 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.16 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
