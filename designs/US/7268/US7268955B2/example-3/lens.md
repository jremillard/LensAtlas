# Zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04

- lens: US7268955B2/example-3
- source: US7268955B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.5 to 98.5
- f_number: 2.04
- half_field_deg: 17.18 to 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imager using the same". It has
21 elements with spherical surfaces only. The focal length is 35.5 to 98.5 mm at f/2.04, with a half
field of 17.18 to 6.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d25 | d32 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.5 | 2.04 | 17.185 | 3.8 | 37.66545 | 1.89124 | 7.97657 | 40.10912 |
| 2 | 59.2 | 2.04 | 10.35 | 18.87409 | 16.68848 | 4.27802 | 5.58979 | 46.00909 |
| 3 | 98.5 | 2.04 | 6.225 | 34.95436 | 1.5 | 8.3678 | 1.5 | 45.0989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 313.8082 | 4.5 | 1.51633 / 64.14 | element 1 |
| 2 | 72.6405 | 9.2208 | air |  |
| 3 | 195.1728 | 7.5 | 1.60311 / 60.64 | element 2 |
| 4 | -672.762 | 13.67432 | air |  |
| 5 | 130.8382 | 8.2 | 1.6779 / 55.34 | element 3 |
| 6 | -273.3399 | 4 | 1.76182 / 26.52 | element 4 |
| 7 | 202.8899 | 3.10952 | air |  |
| 8 | 73.2742 | 10.7436 | 1.497 / 81.54 | element 5 |
| 9 | -216.3256 | d9 | air |  |
| 10 | 196.661 | 2.4 | 1.51633 / 64.14 | element 6 |
| 11 | 30.894 | 6.0148 | air |  |
| 12 | -125.5495 | 2.2 | 1.48749 / 70.23 | element 7 |
| 13 | 48.1609 | 6.4793 | 1.80518 / 25.42 | element 8 |
| 14 | -78.72 | 0.5488 | air |  |
| 15 | -217.4463 | 2 | 1.713 / 53.87 | element 9 |
| 16 | 72.6957 | 5.287 | air |  |
| 17 | -33.7543 | 2.5724 | 1.69895 / 30.13 | element 10 |
| 18 | -109.8588 | d18 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 114.8984 | 4 | 1.72916 / 54.68 | element 11 |
| 21 | -152.555 | 0.2 | air |  |
| 22 | 42.4833 | 8.3291 | 1.497 / 81.54 | element 12 |
| 23 | -52.2912 | 1.5213 | air |  |
| 24 | -48.6852 | 2.1 | 1.7495 / 35.28 | element 13 |
| 25 | -107.1729 | d25 | air |  |
| 26 | -115.504 | 1.9 | 1.62004 / 36.26 | element 14 |
| 27 | 59.991 | 7.0656 | air |  |
| 28 | -23.8258 | 2.1 | 1.62004 / 36.26 | element 15 |
| 29 | -130.1579 | 4.8 | 1.80518 / 25.42 | element 16 |
| 30 | -43.4686 | 0.2 | air |  |
| 31 | -129.709 | 7.2073 | 1.43875 / 94.93 | element 17 |
| 32 | -33.0039 | d32 | air |  |
| 33 | 497.273 | 5.8504 | 1.497 / 81.54 | element 18 |
| 34 | -63.2685 | 0.2 | air |  |
| 35 | 88.062 | 5.9818 | 1.497 / 81.54 | element 19 |
| 36 | -111.587 | 3.4751 | air |  |
| 37 | -49.021 | 2.5 | 1.7495 / 35.28 | element 20 |
| 38 | 200.434 | 0.2 | air |  |
| 39 | 59.3242 | 4.6 | 1.7432 / 49.34 | element 21 |
| 40 | infinity | d40 | air |  |
| 41 | infinity | 4.5 | 1.51633 / 64.14 |  |
| 42 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.5 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 59.2 | mm | 0.237 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 98.5 | mm | 0.394 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
