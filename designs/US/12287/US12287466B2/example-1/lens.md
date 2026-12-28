# Zoom lens, 24 elements, 49.06 to 241.37 mm, f/3.33 to 4.29

- lens: US12287466B2/example-1
- source: US12287466B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 49.06 to 241.37
- f_number: 3.33 to 4.29
- half_field_deg: 16.9 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 24
elements with spherical surfaces only. The focal length is 49.06 to 241.37 mm at f/3.33 to 4.29,
with a half field of 16.9 to 3.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 49.06 | 3.33 | 16.9 | 0.937 | 1.2 | 4.659 | 67.431 |
| 2 | 241.37 | 4.29 | 3.3 | 42.165 | 0.855 | 29.895 | 1.312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.4775 | 2.418 | 1.48749 / 70.24 | element 1 |
| 2 | 58.7428 | 1.516 | air |  |
| 3 | 58.8521 | 4.613 | 1.85 / 23.06 | element 2 |
| 4 | 96.2814 | 7.354 | air |  |
| 5 | -163.0286 | 2.001 | 1.8515 / 40.78 | element 3 |
| 6 | 260.3096 | 0.966 | air |  |
| 7 | 271.9161 | 6.469 | 1.59282 / 68.62 | element 4 |
| 8 | -117.3288 | 12.46 | air |  |
| 9 | 110.7085 | 2.26 | 1.84999 / 22.5 | element 5 |
| 10 | 57.3436 | 9.961 | 1.43875 / 94.66 | element 6 |
| 11 | -905.2974 | 0.121 | air |  |
| 12 | 69.0919 | 6.855 | 1.75862 / 52.14 | element 7 |
| 13 | 341.9106 | d13 | air |  |
| 14 | 105.8264 | 3.019 | 1.515 / 78.97 | element 8 |
| 15 | -2383.8024 | d15 | air |  |
| 16 | 120.325 | 3.834 | 1.58781 / 39.22 | element 9 |
| 17 | -114.2799 | 1.2 | 1.9 / 29.29 | element 10 |
| 18 | 41.6814 | 5.043 | air |  |
| 19 | -81.192 | 1.2 | 1.48411 / 86.99 | element 11 |
| 20 | 120.3496 | 0.12 | air |  |
| 21 | 72.3078 | 5.238 | 1.8331 / 23.35 | element 12 |
| 22 | -68.7154 | 1.201 | 1.85067 / 42.93 | element 13 |
| 23 | -214.0806 | d23 | air |  |
| 24 | -76.0385 | 1.01 | 1.82862 / 31.22 | element 14 |
| 25 | 31.7528 | 4.323 | 1.9 / 20.01 | element 15 |
| 26 | 409.8095 | 0.502 | air |  |
| 27 | -422.3158 | 1.001 | 1.9 / 34.08 | element 16 |
| 28 | 157.3193 | d28 | air |  |
| 29 | infinity | 2 | air | stop |
| 30 | 55.61 | 3.984 | 1.76966 / 50.64 | element 17 |
| 31 | -259.7606 | 0.12 | air |  |
| 32 | 31.3186 | 9.148 | 1.4407 / 94.33 | element 18 |
| 33 | -31.3833 | 1.215 | 1.93599 / 26.63 | element 19 |
| 34 | 99.4054 | 7.155 | air |  |
| 35 | 405.5298 | 4.407 | 1.84667 / 23.79 | element 20 |
| 36 | -38.5614 | 5.858 | air |  |
| 37 | 30.0914 | 4.365 | 1.58034 / 39.97 | element 21 |
| 38 | -137.1588 | 1.2 | 1.92253 / 35.65 | element 22 |
| 39 | 19.4709 | 1.223 | air |  |
| 40 | 22.4227 | 3.115 | 1.60584 / 42.31 | element 23 |
| 41 | 63.5554 | 9.146 | air |  |
| 42 | -20.27 | 1.201 | 1.71918 / 55.54 | element 24 |
| 43 | -38.9024 | 5 | air |  |
| 44 | infinity | 2 | 1.51633 / 64.14 |  |
| 45 | infinity | 30.983 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.06 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 241.37 | mm | 0.965 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
