# Telephoto lens, 25 elements, 1000 mm, f/8

- lens: US12405453B2/table-3
- source: US12405453B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 8
- half_field_deg: 1.24
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus
including the same". It has 25 elements with spherical surfaces only. The focal length is 1000 mm at
f/8, with a half field of 1.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.922 | 10.06 | 1.59349 / 67 | element 1 |
| 2 | 7630.475 | 143.66 | air |  |
| 3 | 92.483 | 11.58 | 1.43387 / 95.1 | element 2 |
| 4 | -609.787 | 0.07 | air |  |
| 5 | -571.874 | 1.85 | 1.8061 / 33.3 | element 3 |
| 6 | 110.755 | 0.15 | air |  |
| 7 | 80.471 | 8 | 1.43387 / 95.1 | element 4 |
| 8 | 268.516 | 29.41 | air |  |
| 9 | 74.041 | 3.77 | 1.92286 / 18.9 | element 5 |
| 10 | 114.095 | 0.15 | air |  |
| 11 | 81.951 | 2.1 | 1.83481 / 42.7 | element 6 |
| 12 | 40.678 | 10.1 | 1.437 / 95.1 | element 7 |
| 13 | 212.122 | 13.05 | air |  |
| 14 | infinity | 5 | air | stop |
| 15 | 453.386 | 1.6 | 1.59522 / 67.7 | element 8 |
| 16 | 67.582 | 36.49 | air |  |
| 17 | 250.519 | 1.3 | 1.89286 / 20.4 | element 9 |
| 18 | 41.617 | 4.42 | 1.8061 / 33.3 | element 10 |
| 19 | -260.662 | 8.04 | air |  |
| 20 | 69.888 | 4.44 | 1.6668 / 33 | element 11 |
| 21 | -53.319 | 1.3 | 1.59522 / 67.7 | element 12 |
| 22 | 42.907 | 3.59 | air |  |
| 23 | -112.551 | 1.1 | 1.7725 / 49.6 | element 13 |
| 24 | 63.547 | 3 | air |  |
| 25 | 71.157 | 2.95 | 1.76182 / 26.5 | element 14 |
| 26 | -3456.991 | 2.76 | air |  |
| 27 | 67.168 | 2.77 | 1.68893 / 31.1 | element 15 |
| 28 | -162.677 | 3.76 | 1.90043 / 37.4 | element 16 |
| 29 | 110.06 | 1.06 | air |  |
| 30 | 146.49 | 1.4 | 1.90043 / 37.4 | element 17 |
| 31 | 58.451 | 6.02 | 1.497 / 81.5 | element 18 |
| 32 | -64.196 | 3.25 | air |  |
| 33 | -101.733 | 1.2 | 1.755 / 52.3 | element 19 |
| 34 | 22.804 | 10.05 | 1.72047 / 34.7 | element 20 |
| 35 | -33.199 | 0.87 | air |  |
| 36 | -26.967 | 1.5 | 1.6993 / 51.1 | element 21 |
| 37 | 48.467 | 9.51 | 1.51742 / 52.4 | element 22 |
| 38 | -24.871 | 0.38 | air |  |
| 39 | -35.8 | 1.2 | 1.61772 / 49.8 | element 23 |
| 40 | 50.064 | 0.3 | air |  |
| 41 | 44.202 | 8.05 | 1.71736 / 29.5 | element 24 |
| 42 | -27.006 | 1.2 | 1.92286 / 20.9 | element 25 |
| 43 | -294.52 | 115.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 115.01 | mm | 0.5 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
