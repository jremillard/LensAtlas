# Camera lens, 22 elements, 19.574 mm, f/2.76

- lens: US10444479B2/example-4
- source: US10444479B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.574
- f_number: 2.76
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 19.574 mm at f/2.76, with a half field of
40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.12413 | 2.798 | 1.91082 / 35.25 | element 1 |
| 2 | 35.07661 | 17.287 | air |  |
| 3 | -183.39794 | 2.402 | 1.91082 / 35.25 | element 2 |
| 4 | 107.49859 | 11.78 | air |  |
| 5 | 73.82309 | 4.012 | 1.82902 / 22.49 | element 3 |
| 6 | 129.79007 | 8.413 | air |  |
| 7 | -379.10409 | 5.476 | 1.43875 / 94.66 | element 4 |
| 8 | -105.28033 | 7.252 | air |  |
| 9 | 147.66757 | 1.801 | 1.69877 / 30.58 | element 5 |
| 10 | 47.2956 | 15.022 | 1.53591 / 75.01 | element 6 |
| 11 | -88.60385 | 0.573 | air |  |
| 12 | 86.40309 | 4.984 | 1.81851 / 47.06 | element 7 |
| 13 | 796.84325 | 1.4 | air |  |
| 14 | 352.78425 | 2.699 | 1.43875 / 94.66 | element 8 |
| 15 | -182.42589 | 1 | air |  |
| 16 | 61.59625 | 1.217 | 2.00069 / 25.46 | element 9 |
| 17 | 28.56184 | 7.891 | air |  |
| 18 | -42.20781 | 1.217 | 1.59277 / 68.63 | element 10 |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 1.228 | 1.43917 / 94.56 | element 11 |
| 21 | 46.4129 | 4.05 | 1.82438 / 22.64 | element 12 |
| 22 | -246.34991 | 21.634 | air |  |
| 23 | -27.28239 | 1.217 | 1.43875 / 94.66 | element 13 |
| 24 | -98.00172 | 29.128 | air |  |
| 25 | infinity | 1.554 | air | stop |
| 26 | 192.5939 | 2.976 | 1.84666 / 23.78 | element 14 |
| 27 | -118.91217 | 0.199 | air |  |
| 28 | 27.67749 | 9.718 | 1.43875 / 94.66 | element 15 |
| 29 | -40.21965 | 1.217 | 1.95375 / 32.32 | element 16 |
| 30 | 162.10282 | 7.205 | air |  |
| 31 | 231.94064 | 4.701 | 1.80519 / 25.47 | element 17 |
| 32 | -50.21696 | 4.267 | air |  |
| 33 | 34.33636 | 1.217 | 1.95375 / 32.32 | element 18 |
| 34 | 17.98758 | 7.555 | 1.6968 / 55.53 | element 19 |
| 35 | 143.89514 | 0.576 | air |  |
| 36 | 125.04862 | 7.554 | 1.43875 / 94.66 | element 20 |
| 37 | -21.83018 | 1.217 | 1.85478 / 24.8 | element 21 |
| 38 | 47.27873 | 18.145 | air |  |
| 39 | 108.2548 | 3.4 | 1.8061 / 40.93 | element 22 |
| 40 | -172.52255 | 0 | air |  |
| 41 | infinity | 2.212 | 1.51633 / 64.14 |  |
| 42 | infinity | 23.518 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.574 | mm | 0.0783 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
