# Camera lens, 10 elements, 34.973 mm, f/1.9

- lens: US10061102B2/example-2
- source: US10061102B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.973
- f_number: 1.9
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 34.973 mm at f/1.9, with a half field
of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 354.85779 | 4.527 | 1.72916 / 54.68 | element 1 |
| 2 | -121.60188 | 22.431 | air |  |
| 3 | -37.65443 | 0.75 | 1.516 / 52 | element 2 |
| 4 | 21.19558 | 5.359 | air |  |
| 5 | 88.3511 | 3.88 | 1.7374 / 29.3 | element 3 |
| 6 | -509.17472 | 7.054 | air |  |
| 7 | infinity | 6.824 | air | stop |
| 8 | -16.10327 | 0.75 | 1.93878 / 18.06 | element 4 |
| 9 | -52.31776 | 0.1 | air |  |
| 10 | -65.61344 | 6.132 | 1.6516 / 58.55 | element 5 |
| 11 | -19.60151 | 0.1 | air |  |
| 12 | -114.81816 | 4.946 | 2.00001 / 15.11 | element 6 |
| 13 | -35.85072 | 9.176 | air |  |
| 14 | 71.31716 | 7.844 | 1.497 / 81.61 | element 7 |
| 15 | -39.64674 | 0.75 | 1.80518 / 25.42 | element 8 |
| 16 | -112.87567 | 11.732 | air |  |
| 17 | 44.74682 | 0.75 | 1.84666 / 23.78 | element 9 |
| 18 | 27.99472 | 12.031 | 1.497 / 81.54 | element 10 |
| 19 | -130.67553 | 4.1 | air |  |
| 20 | infinity | 1.431 | 1.94732 / 33.27 |  |
| 21 | infinity | 29.499 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.973 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
