# Camera lens, 9 elements, 36.019 mm, f/1.88

- lens: US11009676B2/example-2
- source: US11009676B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.019
- f_number: 1.88
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 36.019 mm at f/1.88, with a half field of
14.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.68409 | 2.659 | 1.83481 / 42.72 | element 1 |
| 2 | 96.72661 | 0.2 | air |  |
| 3 | 18.60318 | 5.183 | 1.618 / 63.33 | element 2 |
| 4 | -53.1114 | 0.81 | 1.54072 / 47.23 | element 3 |
| 5 | 12.03665 | 4.547 | air |  |
| 6 | infinity | 5.353 | air | stop |
| 7 | -14.25088 | 1.62 | 1.61293 / 37 | element 4 |
| 8 | 19.92789 | 8 | 1.618 / 63.33 | element 5 |
| 9 | -22.47644 | 0.2 | air |  |
| 10 | 203.35067 | 3.511 | 1.83481 / 42.72 | element 6 |
| 11 | -41.27145 | 2.79 | air |  |
| 12 | -17.81903 | 4.662 | 1.84666 / 23.78 | element 7 |
| 13 | -20.44061 | 0.1 | air |  |
| 14 | 52.53768 | 5.57 | 1.618 / 63.33 | element 8 |
| 15 | -42.34645 | 6.07 | air |  |
| 16 | -30.22328 | 1 | 1.7552 / 27.51 | element 9 |
| 17 | 2525252.52525 | 5 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 6.231 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.019 | mm | 0.144 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
