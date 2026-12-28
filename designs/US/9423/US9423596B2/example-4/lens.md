# Camera lens, 20 elements, 1 mm, f/1.9

- lens: US9423596B2/example-4
- source: US9423596B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 20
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
apparatus". It has 20 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with
a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0436 | 0.39 | 1.7725 / 49.6 | element 1 |
| 2 | 6.6882 | 0.01 | air |  |
| 3 | 1.5472 | 0.11 | 1.56883 / 56.36 | element 2 |
| 4 | 0.9213 | 0.52 | air |  |
| 5 | 4.013 | 0.07 | 1.84661 / 23.78 | element 3 |
| 6 | 0.968 | 0.34 | air |  |
| 7 | -9.287 | 0.07 | 1.52249 / 59.84 | element 4 |
| 8 | 2.0845 | 0.58 | air |  |
| 9 | 7.478 | 0.5 | 1.834 / 37.16 | element 5 |
| 10 | -0.9126 | 0 | 1.56002 / 37.65 | element 6 |
| 11 | -0.9126 | 0.05 | 1.7847 / 26.29 | element 7 |
| 12 | -4.1731 | 0.18 | air |  |
| 13 | 12.0559 | 0.13 | 1.84661 / 23.78 | element 8 |
| 14 | -7.0047 | 0.29 | air |  |
| 15 | -2.301 | 0.05 | 1.816 / 46.62 | element 9 |
| 16 | 13.355 | 0 | 1.56002 / 37.65 | element 10 |
| 17 | 13.355 | 0.2 | 1.84661 / 23.78 | element 11 |
| 18 | -2.0863 | 0.01 | air |  |
| 19 | 1.1627 | 0.13 | 1.48749 / 70.23 | element 12 |
| 20 | 1.6576 | 0.23 | air |  |
| 21 | infinity | 0.16 | air | stop |
| 22 | 2.3427 | 0.07 | 1.56732 / 42.82 | element 13 |
| 23 | 1.3539 | 0.34 | air |  |
| 24 | 3.639 | 0.09 | 1.74 / 28.3 | element 14 |
| 25 | 1.1022 | 0 | 1.56002 / 37.65 | element 15 |
| 26 | 1.1022 | 0.25 | 1.497 / 81.54 | element 16 |
| 27 | -4.3854 | 0.02 | air |  |
| 28 | 22.5077 | 0.26 | 1.497 / 81.54 | element 17 |
| 29 | -0.8813 | 0 | 1.56002 / 37.65 | element 18 |
| 30 | -0.8813 | 0.07 | 1.7847 / 26.29 | element 19 |
| 31 | -3.1054 | 0.21 | air |  |
| 32 | 4.2973 | 0.26 | 1.6779 / 55.34 | element 20 |
| 33 | -2.2915 | 0.14 | air |  |
| 34 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 35 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
