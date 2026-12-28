# Camera lens, 16 elements, 1 mm, f/1.9

- lens: US9612424B2/example-4
- source: US9612424B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.251613 | 0.3417 | 1.883 / 40.76 | element 1 |
| 2 | -13.16385 | 0.0984 | 1.497 / 81.54 | element 2 |
| 3 | 0.833197 | 0.4858 | air |  |
| 4 | 2.287082 | 0.0622 | 1.883 / 40.76 | element 3 |
| 5 | 1.108452 | 0.3389 | air |  |
| 6 | -0.958608 | 0.053 | 1.80809 / 22.76 | element 4 |
| 7 | 1.392784 | 0.3359 | 1.71299 / 53.87 | element 5 |
| 8 | -1.982001 | 0.0572 | air |  |
| 9 | -3.354714 | 0.1648 | 1.85026 / 32.27 | element 6 |
| 10 | -1.534351 | 0.0076 | air |  |
| 11 | 2.058689 | 0.2368 | 1.84666 / 23.88 | element 7 |
| 12 | -4.787336 | 0.5037 | air |  |
| 13 | -1.954583 | 0.0486 | 1.804 / 46.58 | element 8 |
| 14 | 13.888474 | 0.1726 | 1.58913 / 61.14 | element 9 |
| 15 | -1.480484 | 0.2234 | air |  |
| 16 | infinity | 0.3101 | air | stop |
| 17 | 3.579404 | 0.0562 | 1.883 / 40.76 | element 10 |
| 18 | 0.968996 | 0.2218 | 1.497 / 81.54 | element 11 |
| 19 | -2.681773 | 0.0815 | air |  |
| 20 | -0.867107 | 0.0482 | 1.59551 / 39.24 | element 12 |
| 21 | -2.905403 | 0.028 | air |  |
| 22 | -3.34795 | 0.2924 | 1.497 / 81.54 | element 13 |
| 23 | -0.701811 | 0.0514 | 1.84666 / 23.88 | element 14 |
| 24 | -1.158778 | 0.008 | air |  |
| 25 | -7.066487 | 0.2092 | 1.788 / 47.37 | element 15 |
| 26 | -1.54052 | 0.008 | air |  |
| 27 | 6.018227 | 0.1662 | 1.83481 / 42.71 | element 16 |
| 28 | -6.018227 | 0.2007 | air |  |
| 29 | infinity | 0.0923 | 1.51633 / 64.14 |  |
| 30 | infinity | 1.1239 | air | to the image |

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
