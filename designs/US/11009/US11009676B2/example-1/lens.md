# Camera lens, 11 elements, 25.766 mm, f/1.86

- lens: US11009676B2/example-1
- source: US11009676B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.766
- f_number: 1.86
- half_field_deg: 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 25.766 mm at f/1.86, with a half field
of 19.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.49545 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 27.669 | 21.482 | air |  |
| 3 | 50.50962 | 4.562 | 1.83481 / 42.72 | element 2 |
| 4 | -125.73063 | 1.78 | air |  |
| 5 | 21.16426 | 9.795 | 1.59522 / 67.73 | element 3 |
| 6 | -28.9522 | 0.81 | 1.53172 / 48.84 | element 4 |
| 7 | 12.96142 | 5.184 | air |  |
| 8 | infinity | 4.414 | air | stop |
| 9 | -13.49552 | 0.8 | 1.801 / 34.97 | element 5 |
| 10 | 79.02192 | 6.237 | 1.59522 / 67.73 | element 6 |
| 11 | -20.16565 | 0.2 | air |  |
| 12 | -212.8463 | 3.504 | 1.6516 / 58.55 | element 7 |
| 13 | -33.02585 | 0.2 | air |  |
| 14 | 82.58302 | 5.925 | 1.6516 / 58.55 | element 8 |
| 15 | -42.53843 | 0.1 | air |  |
| 16 | 22.68328 | 5.49 | 1.84666 / 23.78 | element 9 |
| 17 | 17.02745 | 2.255 | air |  |
| 18 | 53.2044 | 7 | 1.618 / 63.33 | element 10 |
| 19 | -18.76501 | 4.869 | 1.61293 / 37 | element 11 |
| 20 | 2798710.75014 | 5 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 6.279 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.766 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
