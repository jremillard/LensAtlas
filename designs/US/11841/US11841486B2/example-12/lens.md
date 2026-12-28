# Telephoto lens, 17 elements, 77.634 mm, f/1.65

- lens: US11841486B2/example-12
- source: US11841486B2
- example: Example 12, TABLE-US-00043 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.634
- f_number: 1.65
- half_field_deg: 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 17 elements with spherical surfaces only. The focal length is 77.634 mm at f/1.65, with a half
field of 10.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -291.68052 | 1.8 | 1.64769 / 33.79 | element 1 |
| 2 | 99.99894 | 2.5 | air |  |
| 3 | 177.5393 | 4 | 1.92119 / 23.96 | element 2 |
| 4 | -250.63993 | 0.1 | air |  |
| 5 | 83.49241 | 3.5 | 1.59522 / 67.73 | element 3 |
| 6 | 315.24688 | 0.1 | air |  |
| 7 | 65.26695 | 5.5 | 1.55032 / 75.5 | element 4 |
| 8 | 230.27246 | 0.1 | air |  |
| 9 | 117.55484 | 1.5 | 2.00069 / 25.46 | element 5 |
| 10 | 89.18435 | 10.01 | 1.673 / 38.26 | element 6 |
| 11 | -205.86865 | 1 | air |  |
| 12 | -214.55358 | 1.5 | 1.85896 / 22.73 | element 7 |
| 13 | 81.16463 | 4.51 | 1.62299 / 58.16 | element 8 |
| 14 | 301.17897 | 7.667 | air |  |
| 15 | infinity | 5 | air | stop |
| 16 | -44.85924 | 1 | 1.8919 / 37.13 | element 9 |
| 17 | 78.2519 | 6.01 | 1.72916 / 54.68 | element 10 |
| 18 | -44.95132 | 0.6 | air |  |
| 19 | -344.73789 | 4 | 1.94595 / 17.98 | element 11 |
| 20 | -48.43416 | 1.5 | 1.58144 / 40.75 | element 12 |
| 21 | 36.97488 | 14.908 | air |  |
| 22 | 38.40711 | 5.751 | 1.59522 / 67.73 | element 13 |
| 23 | -82.40638 | 0.1 | air |  |
| 24 | -707.34003 | 5.905 | 1.8515 / 40.78 | element 14 |
| 25 | -45.35298 | 1.36 | 1.6727 / 32.1 | element 15 |
| 26 | 27.74475 | 1.726 | air |  |
| 27 | 31.49767 | 9.688 | 1.804 / 46.53 | element 16 |
| 28 | -172.72812 | 2.1 | air |  |
| 29 | -40.02478 | 1.35 | 1.48749 / 70.44 | element 17 |
| 30 | 129.32128 | 21.402 | air |  |
| 31 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.634 | mm | 0.311 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
