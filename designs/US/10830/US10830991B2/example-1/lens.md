# Wide-angle lens, 16 elements, 10.2 mm, f/1.42

- lens: US10830991B2/example-1
- source: US10830991B2
- example: Example 1, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.2
- f_number: 1.42
- half_field_deg: 49.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 16 elements and 3 aspheric surfaces. The focal length is 10.2 mm
at f/1.42, with a half field of 49.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.908 | 2 | 1.72916 / 54.68 | element 1 |
| 2 | 20.321 | 4.58 | air |  |
| 3 | 28 | 2 | 1.6935 / 53.21 | element 2 |
| 4 | 10.885 | 5 | air | asphere |
| 5 | 18.379 | 5.54 | 1.84666 / 23.78 | element 3 |
| 6 | 74.991 | 1.5 | 2.001 / 29.14 | element 4 |
| 7 | 17.663 | 5.93 | air |  |
| 8 | -18.5 | 1.5 | 1.497 / 81.61 | element 5 |
| 9 | -266.02 | 7.1 | 1.834 / 37.16 | element 6 |
| 10 | -31.031 | 3.17 | air |  |
| 11 | 56.548 | 6.58 | 1.72916 / 54.68 | element 7 |
| 12 | -31.211 | 1.5 | 1.69895 / 30.13 | element 8 |
| 13 | 22.754 | 4 | 1.43875 / 94.93 | element 9 |
| 14 | 182.833 | 0.4 | air |  |
| 15 | 25.179 | 4.98 | 1.80518 / 25.42 | element 10 |
| 16 | 1424.62 | 1.2 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 43.741 | 4.66 | 1.43875 / 94.93 | element 11 |
| 19 | -35.941 | 0.4 | air |  |
| 20 | -78.587 | 4.26 | 1.43875 / 94.93 | element 12 |
| 21 | -16.468 | 1.5 | 1.64769 / 33.79 | element 13 |
| 22 | 80.038 | 4.31 | air |  |
| 23 | -69.005 | 2 | 1.88202 / 37.22 | element 14, asphere |
| 24 | -56.741 | 1.79 | air | asphere |
| 25 | 32.952 | 7.31 | 1.43875 / 94.93 | element 15 |
| 26 | -16.318 | 2.1 | air |  |
| 27 | -50 | 2 | 2.00069 / 25.46 | element 16 |
| 28 | -60 | 10.81 | air |  |
| 29 | infinity | 4 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.025 | 4.6783E-05 | 1.90334E-08 | 3.68882E-10 | 0 |
| 23 | 0 | 5.61311E-05 | 4.2264E-07 | -4.6019E-09 | 0 |
| 24 | 0 | 1.08489E-04 | 5.29311E-07 | -2.43622E-09 | -8.44061E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.47 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
