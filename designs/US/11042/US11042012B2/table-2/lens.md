# Telephoto lens, 18 elements, 490 mm, f/4.12

- lens: US11042012B2/table-2
- source: US11042012B2
- example: Table 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 18 elements with spherical surfaces only. The focal length is 490 mm at
f/4.12, with a half field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.184 | 9.84 | 1.59349 / 67 | element 1 |
| 2 | 7777.408 | 144.07 | air |  |
| 3 | 90.915 | 12.21 | 1.437 / 95.1 | element 2 |
| 4 | -527.016 | 0 | air |  |
| 5 | -527.016 | 1.85 | 1.8061 / 33.3 | element 3 |
| 6 | 112.626 | 0.14 | air |  |
| 7 | 80.019 | 8.3 | 1.437 / 95.1 | element 4 |
| 8 | 289.154 | 26.22 | air |  |
| 9 | 73.539 | 3.98 | 1.92286 / 18.9 | element 5 |
| 10 | 116.802 | 0.15 | air |  |
| 11 | 84.384 | 2.1 | 1.83481 / 42.7 | element 6 |
| 12 | 39.915 | 11.42 | 1.437 / 95.1 | element 7 |
| 13 | 217.108 | 6.41 | air |  |
| 14 | infinity | 3.77 | air | stop |
| 15 | 449.487 | 1.6 | 1.59522 / 67.7 | element 8 |
| 16 | 69.954 | 46.69 | air |  |
| 17 | 200.917 | 1.3 | 1.89286 / 20.4 | element 9 |
| 18 | 38.569 | 4.77 | 1.8061 / 33.3 | element 10 |
| 19 | -622.316 | 1.03 | air |  |
| 20 | 86.674 | 4.54 | 1.6668 / 33 | element 11 |
| 21 | -56.951 | 1.3 | 1.59522 / 67.7 | element 12 |
| 22 | 48.644 | 2.97 | air |  |
| 23 | -148.46 | 1.1 | 1.7725 / 49.6 | element 13 |
| 24 | 72.673 | 4.75 | air |  |
| 25 | 68.402 | 3.23 | 1.76182 / 26.5 | element 14 |
| 26 | -451.612 | 44.09 | air |  |
| 27 | 54.085 | 4.62 | 1.66565 / 35.6 | element 15 |
| 28 | 359.236 | 1.6 | 1.92286 / 20.9 | element 16 |
| 29 | 86.966 | 17.75 | air |  |
| 30 | -68.784 | 1.6 | 1.72916 / 54.7 | element 17 |
| 31 | 238.667 | 1 | air |  |
| 32 | 206.217 | 4.27 | 1.58144 / 40.8 | element 18 |
| 33 | -83.915 | 33.39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 33.39 | mm | 0.245 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
