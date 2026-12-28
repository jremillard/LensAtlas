# Zoom lens, 22 elements, 4.85 to 174.58 mm, f/1.66 to 3.94

- lens: US10288856B2/example-5
- source: US10288856B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 174.58
- f_number: 1.66 to 3.94
- half_field_deg: 33.21 to 1.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 22 elements and 3 aspheric surfaces. The focal length is
4.85 to 174.58 mm at f/1.66 to 3.94, with a half field of 33.21 to 1.01 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.66 | 33.21 | 0.6 | 56.92 | 20.11 | 5.23 |
| 2 | 28.43 | 3.08 | 6.145 | 38.31 | 19.21 | 8.13 | 17.21 |
| 3 | 174.58 | 3.94 | 1.015 | 55.57 | 1.95 | 20.82 | 4.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 799.087 | 1.46 | 1.755 / 52.32 | element 1 |
| 2 | 73.082 | 11.03 | 1.43875 / 94.93 | element 2 |
| 3 | -196.994 | 0.1 | air |  |
| 4 | 190.389 | 1 | 1.64 / 60.08 | element 3 |
| 5 | 59.832 | 9.9 | 1.43875 / 94.93 | element 4 |
| 6 | -1455.027 | 1.76 | air |  |
| 7 | 61.714 | 7.26 | 1.43875 / 94.93 | element 5 |
| 8 | -450.325 | 0.1 | air |  |
| 9 | 48.732 | 5.42 | 1.43875 / 94.93 | element 6 |
| 10 | 154.746 | d10 | air |  |
| 11 | 71.659 | 1 | 1.76802 / 49.24 | element 7, asphere |
| 12 | 7.802 | 5.32 | air |  |
| 13 | -11.8 | 0.52 | 1.497 / 81.54 | element 8 |
| 14 | 14.336 | 3 | 1.801 / 34.97 | element 9 |
| 15 | -147.578 | 1.35 | air |  |
| 16 | -16.733 | 0.5 | 1.43875 / 94.93 | element 10 |
| 17 | 141.49 | 1.87 | 1.64 / 60.08 | element 11 |
| 18 | -27.698 | d18 | air |  |
| 19 | 25.707 | 5 | 1.497 / 81.54 | element 12, asphere |
| 20 | -31.153 | 1 | air | asphere |
| 21 | infinity | 1 | air | stop |
| 22 | 218.223 | 0.7 | 1.6516 / 58.55 | element 13 |
| 23 | 20.813 | 5.3 | 1.43875 / 94.93 | element 14 |
| 24 | -24.583 | 0.2 | air |  |
| 25 | -133.726 | 0.6 | 1.64 / 60.08 | element 15 |
| 26 | 29.637 | d26 | air |  |
| 27 | 21.438 | 3.2 | 1.43875 / 94.93 | element 16 |
| 28 | -26.607 | 0.5 | air |  |
| 29 | 25.184 | 3.2 | 1.43875 / 94.93 | element 17 |
| 30 | -21.7 | 0.6 | 1.72916 / 54.68 | element 18 |
| 31 | 55 | d31 | air |  |
| 32 | 41.612 | 0.6 | 1.72916 / 54.68 | element 19 |
| 33 | 7.442 | 3 | 1.51633 / 64.14 | element 20 |
| 34 | -65.545 | 0.5 | air |  |
| 35 | 17.159 | 0.8 | 1.6779 / 55.34 | element 21 |
| 36 | 7.5 | 2.5 | 1.43875 / 94.93 | element 22 |
| 37 | -112.34 | 4.32 | air |  |
| 38 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 4.86995E-05 | -2.73048E-07 | 1.37129E-10 |
| 19 | 0 | -2.45309E-05 | 2.79409E-08 | 0 |
| 20 | 0 | 2.17978E-05 | 2.23538E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.21 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.145 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 174.58 | mm | 0.698 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.015 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
