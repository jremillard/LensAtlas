# Camera lens, 21 elements, 51.847 mm, f/2.76

- lens: US10274698B2/example-6
- source: US10274698B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.847
- f_number: 2.76
- half_field_deg: 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 51.847 mm at f/2.76, with a half field of
15.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1398.32322 | 2.2 | 1.48749 / 70.24 | element 1 |
| 2 | 63.1491 | 1.263 | air |  |
| 3 | 63.94753 | 3.41 | 1.80518 / 25.42 | element 2 |
| 4 | 99.22039 | 6.256 | air |  |
| 5 | -196.6778 | 2.2 | 1.91082 / 35.25 | element 3 |
| 6 | 507.92605 | 1.108 | air |  |
| 7 | 283.91953 | 6.515 | 1.497 / 81.54 | element 4 |
| 8 | -100.37626 | 11.595 | air |  |
| 9 | 101.55086 | 2.3 | 1.76145 / 27.08 | element 5 |
| 10 | 55.57878 | 8.703 | 1.497 / 81.54 | element 6 |
| 11 | -980.01504 | 0.12 | air |  |
| 12 | 60.44557 | 5.616 | 1.68831 / 56.95 | element 7 |
| 13 | 184.29116 | 1.005 | air |  |
| 14 | 34.84783 | 7.198 | 1.48749 / 70.24 | element 8 |
| 15 | -1109.89697 | 1.459 | air |  |
| 16 | 139.49273 | 0.999 | 1.72916 / 54.68 | element 9 |
| 17 | 25.1897 | 5.819 | air |  |
| 18 | -47.30236 | 1 | 1.65809 / 56.13 | element 10 |
| 19 | 31.19045 | 0.826 | air |  |
| 20 | 34.13619 | 4.473 | 1.82291 / 25.73 | element 11 |
| 21 | -202.48903 | 3.237 | air |  |
| 22 | -54.52775 | 0.999 | 1.8026 / 36.79 | element 12 |
| 23 | 432.28336 | 34.239 | air |  |
| 24 | infinity | 1.549 | air | stop |
| 25 | 142.28787 | 1.77 | 1.84667 / 23.83 | element 13 |
| 26 | -835.73264 | 0.2 | air |  |
| 27 | 32.20887 | 9.431 | 1.53775 / 74.7 | element 14 |
| 28 | -24.40195 | 1.099 | 1.88331 / 27.02 | element 15 |
| 29 | -265.91809 | 6.283 | air |  |
| 30 | -19293.77322 | 3.946 | 1.84667 / 23.79 | element 16 |
| 31 | -38.72408 | 1 | air |  |
| 32 | 33.02507 | 1.1 | 1.95375 / 32.32 | element 17 |
| 33 | 18.89343 | 8.055 | 1.79062 / 48.94 | element 18 |
| 34 | 75.90285 | 1.777 | air |  |
| 35 | -236.94405 | 3.468 | 1.43875 / 94.66 | element 19 |
| 36 | -22.63119 | 2 | 1.91082 / 35.25 | element 20 |
| 37 | 33.63848 | 15.942 | air |  |
| 38 | 48.85612 | 3.036 | 1.88571 / 29.49 | element 21 |
| 39 | 273.66168 | 0 | air |  |
| 40 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 41 | infinity | 24.611 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.847 | mm | 0.207 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
