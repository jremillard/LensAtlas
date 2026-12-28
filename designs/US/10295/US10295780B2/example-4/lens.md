# Telephoto lens, 15 elements, 78.36 mm, f/2.89

- lens: US10295780B2/example-4
- source: US10295780B2
- example: Example 4, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.36
- f_number: 2.89
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 78.36 mm at f/2.89, with a half
field of 10.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.939 | 4.44 | 1.804 / 46.58 | element 1 |
| 2 | -122.939 | 0.1 | air |  |
| 3 | 39.2345 | 4.16 | 1.53775 / 74.7 | element 2 |
| 4 | 221.7874 | 1.26 | air |  |
| 5 | -159.9964 | 1.1 | 1.6727 / 32.1 | element 3 |
| 6 | 25.7668 | 3.5 | air |  |
| 7 | 28.554 | 5.51 | 1.618 / 63.33 | element 4 |
| 8 | -118.3632 | 2.18 | air |  |
| 9 | -102.3171 | 0.92 | 1.51742 / 52.43 | element 5 |
| 10 | 25.7862 | 2.72 | air |  |
| 11 | -474.6884 | 0.89 | 1.83481 / 42.72 | element 6 |
| 12 | 22.3038 | 3.75 | 2.00069 / 25.46 | element 7 |
| 13 | 99.0563 | 19.62 | air |  |
| 14 | infinity | 20.53 | air | stop |
| 15 | 317.6974 | 4.2 | 1.43875 / 94.94 | element 8 |
| 16 | -41.048 | 0.1 | air |  |
| 17 | 40.3575 | 6 | 1.497 / 81.54 | element 9 |
| 18 | -28.4002 | 1.5 | 1.74077 / 27.79 | element 10 |
| 19 | -54.7673 | 6.56 | air |  |
| 20 | -52.619 | 3.65 | 1.92119 / 23.96 | element 11 |
| 21 | -22.8922 | 0.96 | 1.6935 / 53.2 | element 12 |
| 22 | 29.6381 | 4.49 | air |  |
| 23 | 40.5146 | 5.6 | 1.72 / 41.98 | element 13 |
| 24 | -48.2907 | 2.5 | air |  |
| 25 | -38.3276 | 3.98 | 1.883 / 40.76 | element 14 |
| 26 | -25.7514 | 1.57 | 1.80809 / 22.76 | element 15 |
| 27 | -483.2442 | 27.72 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.36 | mm | 0.313 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
