# Camera lens, 13 elements, 1 mm, f/1.9

- lens: US9122038B2/example-1
- source: US9122038B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
24.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.45973 | 0.17797 | 1.7725 / 49.6 | element 1 |
| 2 | infinity | 0.01285 | air |  |
| 3 | 1.45911 | 0.0534 | 1.48749 / 70.23 | element 2 |
| 4 | 0.67242 | 0.31686 | air |  |
| 5 | -2.05344 | 0.04272 | 1.48749 / 70.23 | element 3 |
| 6 | 1.1273 | 0.0493 | air |  |
| 7 | 2.08154 | 0.04201 | 1.497 / 81.54 | element 4 |
| 8 | 0.86093 | 0.23362 | air |  |
| 9 | 1.39206 | 0.22035 | 1.71299 / 53.87 | element 5 |
| 10 | -1.49344 | 0.04043 | 1.59551 / 39.24 | element 6 |
| 11 | -3.39189 | 0.01142 | air |  |
| 12 | 1.29707 | 0.51398 | 1.71299 / 53.87 | element 7 |
| 13 | -0.84547 | 0.03881 | 1.60342 / 38.03 | element 8 |
| 14 | 0.91039 | 0.17561 | air |  |
| 15 | infinity | 0.34041 | air | stop |
| 16 | infinity | 0.0257 | air |  |
| 17 | -3.29669 | 0.07819 | 1.71299 / 53.87 | element 9 |
| 18 | -1.09596 | 0.05247 | air |  |
| 19 | -0.57148 | 0.03616 | 1.58144 / 40.75 | element 10 |
| 20 | 2.07628 | 0.25556 | 1.497 / 81.54 | element 11 |
| 21 | -0.70628 | 0.00714 | air |  |
| 22 | -10.54116 | 0.07419 | 1.59522 / 67.74 | element 12 |
| 23 | -2.36613 | 0.00714 | air |  |
| 24 | 1.54967 | 0.14214 | 1.62041 / 60.29 | element 13 |
| 25 | -7.75941 | 0.91259 | air |  |
| 26 | infinity | 0.10851 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.05714 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
