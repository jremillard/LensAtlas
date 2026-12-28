# Zoom lens, 22 elements, 15.04 to 30.07 mm, f/2.81 to 2.82

- lens: US10168514B2/example-5
- source: US10168514B2
- example: Example 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.04 to 30.07
- f_number: 2.81 to 2.82
- half_field_deg: 45.4 to 24.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 15.04 to 30.07 mm at f/2.81 to 2.82, with
a half field of 45.4 to 24.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.04 | 2.81 | 45.4 | 1.5 | 1.03 | 22.58 | 13.48 |
| 2 | 24.06 | 2.82 | 30.29 | 16.45 | 7.29 | 8.21 | 6.65 |
| 3 | 30.07 | 2.82 | 24.86 | 24.1 | 9.42 | 3.77 | 1.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.62031 | 2.30005 | 1.949521 / 33.05 | element 1 |
| 2 | 33.55709 | 12.80096 | air |  |
| 3 | 17774.08323 | 2.55145 | 1.949953 / 33 | element 2 |
| 4 | 48.77444 | 16.38648 | air |  |
| 5 | 47.25809 | 4.00083 | 1.900321 / 20.25 | element 3 |
| 6 | 54.64595 | 6.88748 | air |  |
| 7 | 6086.25376 | 6.91509 | 1.498133 / 81.35 | element 4 |
| 8 | -121.03277 | 4.71587 | air |  |
| 9 | -1992.16137 | 2.76982 | 1.727392 / 30.22 | element 5 |
| 10 | 41.841 | 13.12012 | 1.496408 / 83.04 | element 6 |
| 11 | -157.26286 | 0.12018 | air |  |
| 12 | 91.22552 | 6.4372 | 1.849215 / 43.87 | element 7 |
| 13 | -117.22381 | d13 | air |  |
| 14 | 73.4117 | 3.84485 | 1.592824 / 68.62 | element 8 |
| 15 | -221.58782 | d15 | air |  |
| 16 | 60.15039 | 1.4 | 1.884426 / 39.56 | element 9 |
| 17 | 27.3224 | 6.27678 | air |  |
| 18 | -44.86932 | 1.32764 | 1.43875 / 94.66 | element 10 |
| 19 | 29.79551 | 3.20898 | air |  |
| 20 | 33.82389 | 5.61024 | 1.592701 / 35.31 | element 11 |
| 21 | -44.0733 | 1.18168 | 1.592824 / 68.62 | element 12 |
| 22 | 560.27952 | d22 | air |  |
| 23 | -26.17302 | 1.15036 | 1.743039 / 46.08 | element 13 |
| 24 | -50.26395 | d24 | air |  |
| 25 | infinity | 3.89485 | air | stop |
| 26 | 168.20262 | 4.68647 | 1.893976 / 22.43 | element 14 |
| 27 | -89.33131 | 2.51678 | air |  |
| 28 | 33.85867 | 8.90299 | 1.496999 / 81.54 | element 15 |
| 29 | -31.74252 | 1.10794 | 1.923069 / 35.24 | element 16 |
| 30 | 350.07661 | 7.85137 | air |  |
| 31 | 143.67744 | 5.98992 | 1.750932 / 43.62 | element 17 |
| 32 | -47.84735 | 1 | air |  |
| 33 | 45.68984 | 1.10099 | 1.953748 / 32.32 | element 18 |
| 34 | 18.23027 | 5.5486 | 1.753938 / 52.44 | element 19 |
| 35 | 179.72572 | 0.3116 | air |  |
| 36 | 37.98016 | 12.14872 | 1.43875 / 94.66 | element 20 |
| 37 | -24.96656 | 1.01177 | 2.001003 / 29.13 | element 21 |
| 38 | 26.69269 | 0.83583 | air |  |
| 39 | 39.93458 | 6.64945 | 1.473253 / 62.4 | element 22 |
| 40 | -57.6739 | 0 | air |  |
| 41 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 42 | infinity | 20.23794 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.04 | mm | 0.0602 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.06 | mm | 0.0962 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 30.07 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
