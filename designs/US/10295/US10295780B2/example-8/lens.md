# Camera lens, 14 elements, 61.73 mm, f/2.89

- lens: US10295780B2/example-8
- source: US10295780B2
- example: Example 8, TABLE-US-00025 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 61.73
- f_number: 2.89
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 61.73 mm at f/2.89, with a half field
of 13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.1574 | 5 | 1.72916 / 54.68 | element 1 |
| 2 | -79.074 | 0.1 | air |  |
| 3 | 42.681 | 3.64 | 1.788 / 47.37 | element 2 |
| 4 | 724.664 | 1.08 | air |  |
| 5 | -125.9666 | 1.1 | 1.71736 / 29.52 | element 3 |
| 6 | 21.1617 | 1.04 | air |  |
| 7 | 22.3897 | 3.9 | 1.8515 / 40.78 | element 4 |
| 8 | 214.9291 | 0.87 | air |  |
| 9 | -440.056 | 0.92 | 1.6727 / 32.1 | element 5 |
| 10 | 20.8243 | 2.8 | air |  |
| 11 | -77.9317 | 0.87 | 1.69895 / 30.13 | element 6 |
| 12 | 22.8389 | 3.58 | 2.00272 / 19.32 | element 7 |
| 13 | 7632.2477 | 17.09 | air |  |
| 14 | infinity | 14.7 | air | stop |
| 15 | 239.546 | 3.57 | 1.497 / 81.54 | element 8 |
| 16 | -34.009 | 0.3 | air |  |
| 17 | 36.7864 | 4.99 | 1.6968 / 55.53 | element 9 |
| 18 | -32.1878 | 2.34 | 1.92286 / 18.9 | element 10 |
| 19 | -121.7957 | 1.97 | air |  |
| 20 | -139.3993 | 4 | 1.92119 / 23.96 | element 11 |
| 21 | -21.7994 | 0.96 | 1.83481 / 42.72 | element 12 |
| 22 | 22.9173 | 4 | air |  |
| 23 | 73.5605 | 1.8 | 1.5168 / 64.2 | element 13 |
| 24 | 66.0768 | 0.41 | air |  |
| 25 | 28.1795 | 4 | 1.755 / 52.32 | element 14 |
| 26 | 87.0844 | 25.64 | air |  |
| 27 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 61.73 | mm | 0.247 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
