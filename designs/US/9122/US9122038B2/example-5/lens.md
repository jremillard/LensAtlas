# Camera lens, 13 elements, 1 mm, f/1.9

- lens: US9122038B2/example-5
- source: US9122038B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 24.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
24.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.8291 | 0.15374 | 1.7725 / 49.6 | element 1 |
| 2 | -4.12152 | 0.01287 | air |  |
| 3 | 1.12176 | 0.05233 | 1.51633 / 64.14 | element 2 |
| 4 | 0.68812 | 0.34196 | air |  |
| 5 | -1.16157 | 0.04576 | 1.48749 / 70.23 | element 3 |
| 6 | 0.94298 | 0.20508 | air |  |
| 7 | 2.84005 | 0.36665 | 1.755 / 52.32 | element 4 |
| 8 | -1.3388 | 0.04375 | 1.64769 / 33.79 | element 5 |
| 9 | -2.06414 | 0.01145 | air |  |
| 10 | infinity | 0.05719 | air |  |
| 11 | 0.9309 | 0.26146 | 1.7725 / 49.6 | element 6 |
| 12 | -1.28012 | 0.03615 | 1.59551 / 39.24 | element 7 |
| 13 | 0.75149 | 0.1842 | air |  |
| 14 | infinity | 0.38546 | air | stop |
| 15 | -13.8554 | 0.07213 | 1.71299 / 53.87 | element 8 |
| 16 | -1.46093 | 0.06815 | air |  |
| 17 | -0.63339 | 0.15717 | 1.59551 / 39.24 | element 9 |
| 18 | 1.64561 | 0.22973 | 1.497 / 81.54 | element 10 |
| 19 | -0.8663 | 0.00572 | air |  |
| 20 | -27.56004 | 0.09885 | 1.618 / 63.33 | element 11 |
| 21 | -1.76036 | 0.00572 | air |  |
| 22 | 5.49136 | 0.04498 | 1.59551 / 39.24 | element 12 |
| 23 | 1.63089 | 0.13978 | 1.755 / 52.32 | element 13 |
| 24 | -6.46275 | 0.8866 | air |  |
| 25 | infinity | 0.10867 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.05719 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
