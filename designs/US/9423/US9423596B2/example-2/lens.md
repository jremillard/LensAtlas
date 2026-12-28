# Camera lens, 19 elements, 1 mm, f/1.9

- lens: US9423596B2/example-2
- source: US9423596B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Retrofocus-type wide angle lens and imaging
apparatus". It has 19 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with
a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9025 | 0.25 | 1.7725 / 49.6 | element 1 |
| 2 | 10.8485 | 0.01 | air |  |
| 3 | 2.6263 | 0.07 | 1.618 / 63.33 | element 2 |
| 4 | 0.9882 | 0.54 | air |  |
| 5 | 4.7821 | 0.07 | 1.80518 / 25.42 | element 3 |
| 6 | 1.1788 | 0.39 | air |  |
| 7 | 4.7936 | 0.07 | 1.48749 / 70.23 | element 4 |
| 8 | 2.025 | 0.56 | air |  |
| 9 | 7.2681 | 0.51 | 1.90366 / 31.32 | element 5 |
| 10 | -0.9675 | 0 | 1.56002 / 37.65 | element 6 |
| 11 | -0.9675 | 0.07 | 1.84661 / 23.78 | element 7 |
| 12 | -3.7364 | 0.24 | air |  |
| 13 | -1.9899 | 0.05 | 1.6134 / 44.27 | element 8 |
| 14 | 11.2136 | 0 | 1.56002 / 37.65 | element 9 |
| 15 | 11.2136 | 0.2 | 1.7847 / 26.29 | element 10 |
| 16 | -2.0835 | 0.42 | air |  |
| 17 | infinity | 0.19 | air | stop |
| 18 | 1.1966 | 0.13 | 1.51823 / 58.9 | element 11 |
| 19 | 1.8536 | 0.35 | air |  |
| 20 | 2.2069 | 0.07 | 1.48749 / 70.23 | element 12 |
| 21 | 1.2994 | 0.23 | air |  |
| 22 | 2.4302 | 0.08 | 1.80518 / 25.42 | element 13 |
| 23 | 1.1385 | 0 | 1.56002 / 37.65 | element 14 |
| 24 | 1.1385 | 0.23 | 1.497 / 81.54 | element 15 |
| 25 | -4.4382 | 0.01 | air |  |
| 26 | 4.9724 | 0.26 | 1.497 / 81.54 | element 16 |
| 27 | -1.0627 | 0 | 1.56002 / 37.65 | element 17 |
| 28 | -1.0627 | 0.14 | 1.80518 / 25.42 | element 18 |
| 29 | -3.9192 | 0.14 | air |  |
| 30 | 59.8513 | 0.16 | 1.8 / 29.84 | element 19 |
| 31 | -2.9973 | 1.21 | air |  |
| 32 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
