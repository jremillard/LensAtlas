# Camera lens, 14 elements, 116.312 mm, f/4.12

- lens: US10274709B2/example-3
- source: US10274709B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 116.312
- f_number: 4.12
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 116.312 mm at f/4.12, with a half
field of 14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.12073 | 4.852 | 1.48749 / 70.24 | element 1 |
| 2 | -423.87755 | 0.15 | air |  |
| 3 | 46.47039 | 6.246 | 1.497 / 81.54 | element 2 |
| 4 | -182.16226 | 1.3 | 1.72047 / 34.71 | element 3 |
| 5 | 36.76489 | 0.76 | air |  |
| 6 | 46.4585 | 3.996 | 1.83481 / 42.72 | element 4 |
| 7 | 525.46653 | 3.049 | air |  |
| 8 | -303.01778 | 1.3 | 1.83481 / 42.72 | element 5 |
| 9 | 35.34355 | 5.236 | air |  |
| 10 | -89.44772 | 1.31 | 1.56732 / 42.82 | element 6 |
| 11 | 35.92053 | 5.5 | 1.85478 / 24.8 | element 7 |
| 12 | -350.37437 | 21.356 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 104.33762 | 6.227 | 1.59522 / 67.73 | element 8 |
| 15 | -36.53939 | 1.3 | 1.834 / 37.16 | element 9 |
| 16 | -78.35512 | 24.639 | air |  |
| 17 | -98.53784 | 2.681 | 1.8 / 29.84 | element 10 |
| 18 | -48.81399 | 1.061 | air |  |
| 19 | 165.53791 | 6.179 | 1.497 / 81.54 | element 11 |
| 20 | -39.83303 | 1.3 | 1.74 / 28.3 | element 12 |
| 21 | -142.11339 | 25.029 | air |  |
| 22 | -50.34783 | 1.31 | 1.79952 / 42.22 | element 13 |
| 23 | 42.38871 | 6.25 | 1.85026 / 32.27 | element 14 |
| 24 | 7916.50148 | 36.726 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.031 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 116.312 | mm | 0.465 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
