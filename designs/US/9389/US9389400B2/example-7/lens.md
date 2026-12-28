# Camera lens, 23 elements, 51.516 mm, f/2.88

- lens: US9389400B2/example-7
- source: US9389400B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.516
- f_number: 2.88
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.516 mm at f/2.88, with a half field of
15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 358.57195 | 2.32 | 1.801 / 34.97 | element 1 |
| 2 | 85.0978 | 7.2 | 1.497 / 81.54 | element 2 |
| 3 | -386.19076 | 0.2 | air |  |
| 4 | 72.25745 | 6.972 | 1.43875 / 94.94 | element 3 |
| 5 | infinity | 0.2 | air |  |
| 6 | 69.93587 | 5.2 | 1.497 / 81.54 | element 4 |
| 7 | 235.70554 | 1.191 | air |  |
| 8 | 96.21157 | 6.291 | 1.72047 / 34.71 | element 5 |
| 9 | -43.59489 | 1.53 | 1.6223 / 53.17 | element 6 |
| 10 | 24.59706 | 5.6 | air |  |
| 11 | -73.2912 | 1.41 | 1.497 / 81.54 | element 7 |
| 12 | 27.09637 | 4 | 1.84661 / 23.88 | element 8 |
| 13 | 123.98633 | 2.799 | air |  |
| 14 | -30.96977 | 1.2 | 1.91082 / 35.25 | element 9 |
| 15 | 353.74684 | 14.409 | air |  |
| 16 | -406.80952 | 2.85 | 1.801 / 34.97 | element 10 |
| 17 | -43.60631 | 0.1 | air |  |
| 18 | 74.86402 | 4.26 | 1.618 / 63.33 | element 11 |
| 19 | -43.68363 | 1.17 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | 29.09 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 28.04424 | 7.05 | 1.497 / 81.54 | element 13 |
| 23 | -59.60296 | 0.15 | air |  |
| 24 | 34.7725 | 2.57 | 1.65412 / 39.68 | element 14 |
| 25 | 89.21437 | 1.8 | air |  |
| 26 | -51.39895 | 1.11 | 1.90366 / 31.31 | element 15 |
| 27 | 24.25217 | 5.266 | 1.497 / 81.54 | element 16 |
| 28 | -60.88125 | 2.8 | air |  |
| 29 | 733.80887 | 3.771 | 1.80518 / 25.42 | element 17 |
| 30 | -23.2969 | 0.95 | 1.58913 / 61.13 | element 18 |
| 31 | 39.10301 | 2.801 | air |  |
| 32 | -39.71546 | 1 | 1.801 / 34.97 | element 19 |
| 33 | 62.3488 | 4.199 | air |  |
| 34 | 54.23606 | 5.285 | 1.8 / 29.84 | element 20 |
| 35 | -37.12789 | 4.367 | air |  |
| 36 | 51.75623 | 6.461 | 1.48749 / 70.24 | element 21 |
| 37 | -25.77385 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -86.83396 | 4.4 | air |  |
| 39 | -27.4397 | 1.26 | 1.91082 / 35.25 | element 23 |
| 40 | -40.9808 | 25.514 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 2.000804 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.516 | mm | 0.206 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
