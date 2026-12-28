# Camera lens, 11 elements, 34.489 mm, f/1.85

- lens: US11009676B2/example-3
- source: US11009676B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.489
- f_number: 1.85
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 34.489 mm at f/1.85, with a half field
of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.39228 | 1 | 1.6727 / 32.1 | element 1 |
| 2 | 27.11437 | 15.722 | air |  |
| 3 | 33.68542 | 5.401 | 1.8 / 29.84 | element 2 |
| 4 | -232.99734 | 2.194 | air |  |
| 5 | 21.30913 | 7.26 | 1.618 / 63.33 | element 3 |
| 6 | -34.56535 | 0.8 | 1.62004 / 36.26 | element 4 |
| 7 | 14.03959 | 7.142 | air |  |
| 8 | infinity | 7.481 | air | stop |
| 9 | -13.83387 | 0.8 | 1.6398 / 34.47 | element 5 |
| 10 | 72.48789 | 7.398 | 1.618 / 63.33 | element 6 |
| 11 | -21.80272 | 0.2 | air |  |
| 12 | -264.07626 | 3.762 | 1.6516 / 58.55 | element 7 |
| 13 | -37.16619 | 0.2 | air |  |
| 14 | 76.83307 | 8.552 | 1.6516 / 58.55 | element 8 |
| 15 | -85.69829 | 1.779 | air |  |
| 16 | 267.06657 | 7.01 | 1.5168 / 64.2 | element 9 |
| 17 | 32.6251 | 7 | 1.618 / 63.33 | element 10 |
| 18 | -41.27857 | 3.364 | air |  |
| 19 | -32.59003 | 1 | 1.91082 / 35.25 | element 11 |
| 20 | -426.72108 | 5 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 6.295 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.489 | mm | 0.138 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
