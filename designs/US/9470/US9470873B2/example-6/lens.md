# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9470873B2/example-6
- source: US9470873B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.33808 | 0.1712 | 1.83481 / 42.73 | element 1 |
| 2 | -54.08572 | 0.0069 | air |  |
| 3 | 1.56287 | 0.0759 | 1.497 / 81.54 | element 2 |
| 4 | 0.68363 | 0.3373 | air |  |
| 5 | -2.11966 | 0.0517 | 1.84661 / 23.78 | element 3 |
| 6 | 1.22228 | 0.3344 | air |  |
| 7 | -2.69911 | 0.2148 | 1.90366 / 31.32 | element 4 |
| 8 | -1.48146 | 0.1333 | air |  |
| 9 | 1.40156 | 0.1655 | 1.90366 / 31.32 | element 5 |
| 10 | 105.03735 | 0.2054 | air |  |
| 11 | -10.87599 | 0.0517 | 1.57501 / 41.5 | element 6 |
| 12 | 1.82025 | 0.1402 | air |  |
| 13 | -1.30347 | 0.0523 | 1.84661 / 23.78 | element 7 |
| 14 | -3.5905 | 0.1042 | 1.497 / 81.54 | element 8 |
| 15 | -1.71013 | 0.0069 | air |  |
| 16 | -9.91618 | 0.1245 | 1.84661 / 23.78 | element 9 |
| 17 | -1.6593 | 0.0793 | air |  |
| 18 | infinity | 0.2299 | air | stop |
| 19 | 3.22931 | 0.085 | 1.804 / 46.57 | element 10 |
| 20 | -14.73196 | 0.2424 | air |  |
| 21 | 10.86565 | 0.0414 | 1.62588 / 35.7 | element 11 |
| 22 | 1.15233 | 0.0517 | air |  |
| 23 | 2.80882 | 0.3173 | 1.497 / 81.54 | element 12 |
| 24 | -0.64662 | 0.092 | 1.84661 / 23.78 | element 13 |
| 25 | -1.40016 | 0.0069 | air |  |
| 26 | -12.94907 | 0.0819 | 1.57099 / 50.8 | element 14 |
| 27 | -3.32031 | 0.383 | air |  |
| 28 | -220.07327 | 0.1672 | 1.58913 / 61.14 | element 15 |
| 29 | -1.455 | 0.8768 | air |  |
| 30 | infinity | 0.0793 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
