# Camera lens, 17 elements, 99.75 mm, f/2.92

- lens: US11372206B2/example-5
- source: US11372206B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.75
- f_number: 2.92
- half_field_deg: 12.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system with two lens groups of +−
refractive powers having five lens subgroups of +−+−− refractive powers, and image pickup apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 99.75 mm
at f/2.92, with a half field of 12.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.802 | 5.39 | 1.6968 / 55.5 | element 1 |
| 2 | -120.679 | 0.2 | air |  |
| 3 | 56.196 | 3.79 | 1.72916 / 54.7 | element 2 |
| 4 | 314.257 | 1.38 | air |  |
| 5 | -255.844 | 1.2 | 1.92286 / 18.9 | element 3 |
| 6 | 220.01 | 1 | air |  |
| 7 | 57.172 | 1.2 | 1.95375 / 32.3 | element 4 |
| 8 | 31.056 | 1.81 | air |  |
| 9 | 31.982 | 5.32 | 1.59522 / 67.7 | element 5 |
| 10 | -268.045 | 1.74 | air |  |
| 11 | -103.641 | 0.9 | 1.804 / 46.5 | element 6 |
| 12 | 32.033 | 5.37 | air |  |
| 13 | -85.685 | 0.9 | 1.51823 / 58.9 | element 7 |
| 14 | 38.727 | 3.2 | 1.95906 / 17.5 | element 8 |
| 15 | 225.083 | 33.53 | air |  |
| 16 | infinity | 1.3 | air | stop |
| 17 | 124.193 | 5.74 | 1.59522 / 67.7 | element 9 |
| 18 | -47.911 | 0.2 | air |  |
| 19 | 55.941 | 7.8 | 1.59522 / 67.7 | element 10 |
| 20 | -35.16 | 0.94 | 1.84666 / 23.8 | element 11 |
| 21 | -89.24 | 3.46 | air |  |
| 22 | -52.63 | 0.99 | 1.83481 / 42.7 | element 12 |
| 23 | 45.601 | 12.37 | air |  |
| 24 | 106.338 | 6.96 | 1.5927 / 35.3 | element 13 |
| 25 | -36.345 | 33.46 | air |  |
| 26 | -32.727 | 3.51 | 1.5927 / 35.3 | element 14 |
| 27 | -23.215 | 1.21 | 2.00069 / 25.5 | element 15 |
| 28 | -82.446 | 3.17 | air |  |
| 29 | -32.333 | 1.5 | 1.673 / 38.1 | element 16 |
| 30 | -42.156 | 0.2 | air |  |
| 31 | -49.146 | 4.74 | 1.8515 / 40.8 | element 17 |
| 32 | -29.414 | 14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.75 | mm | 0.399 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.24 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.1358): the printed height is that without distortion.
