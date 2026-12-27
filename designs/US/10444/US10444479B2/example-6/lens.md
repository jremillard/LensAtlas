# Camera lens, 22 elements, 18.592 mm, f/2.75

- lens: US10444479B2/example-6
- source: US10444479B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.592
- f_number: 2.75
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 18.592 mm at f/2.75, with a half field of
39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.81199 | 1.985 | 1.91082 / 35.25 | element 1 |
| 2 | 32.04995 | 14.013 | air |  |
| 3 | -169.85281 | 1.7 | 1.91082 / 35.25 | element 2 |
| 4 | 98.50747 | 10.073 | air |  |
| 5 | 64.5013 | 3.696 | 1.80809 / 22.76 | element 3 |
| 6 | 117.95395 | 7.691 | air |  |
| 7 | -403.81604 | 5 | 1.43875 / 94.66 | element 4 |
| 8 | -97.82956 | 6.601 | air |  |
| 9 | 134.88124 | 1.699 | 1.68893 / 31.07 | element 5 |
| 10 | 41.155 | 13.633 | 1.53775 / 74.7 | element 6 |
| 11 | -81.84788 | 0.119 | air |  |
| 12 | 74.80796 | 4.299 | 1.816 / 46.62 | element 7 |
| 13 | 581.93071 | 1.726 | air |  |
| 14 | 414.70166 | 2.982 | 1.43875 / 94.66 | element 8 |
| 15 | -192.35317 | 1.184 | air |  |
| 16 | 60.59836 | 1.1 | 2.00069 / 25.46 | element 9 |
| 17 | 26.58276 | 6.718 | air |  |
| 18 | -41.83532 | 1.1 | 1.59282 / 68.62 | element 10 |
| 19 | infinity | 1.3 | air |  |
| 20 | infinity | 1.11 | 1.43875 / 94.66 | element 11 |
| 21 | 41.416 | 3.799 | 1.80809 / 22.76 | element 12 |
| 22 | -208.57686 | 17.241 | air |  |
| 23 | -25.69507 | 1.1 | 1.43875 / 94.66 | element 13 |
| 24 | -97.61823 | 25.173 | air |  |
| 25 | infinity | 1.551 | air | stop |
| 26 | 161.8265 | 2.794 | 1.84666 / 23.78 | element 14 |
| 27 | -112.24837 | 0.2 | air |  |
| 28 | 24.9385 | 8.887 | 1.43875 / 94.66 | element 15 |
| 29 | -36.507 | 1.1 | 1.95375 / 32.32 | element 16 |
| 30 | 144.41888 | 7.038 | air |  |
| 31 | 202.67016 | 4.161 | 1.80519 / 25.47 | element 17 |
| 32 | -45.0517 | 3.087 | air |  |
| 33 | 30.9607 | 1.1 | 1.95375 / 32.32 | element 18 |
| 34 | 16.393 | 7.709 | 1.6968 / 55.53 | element 19 |
| 35 | 124.08371 | 0.249 | air |  |
| 36 | 119.2749 | 6.41 | 1.43875 / 94.66 | element 20 |
| 37 | -19.731 | 1.1 | 1.85478 / 24.8 | element 21 |
| 38 | 41.19779 | 13.499 | air |  |
| 39 | 96.3305 | 3.006 | 1.8061 / 40.93 | element 22 |
| 40 | -171.61879 | 24.783 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.592 | mm | 0.0744 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
