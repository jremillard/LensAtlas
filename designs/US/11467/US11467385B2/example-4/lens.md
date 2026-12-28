# Camera lens, 20 elements, 97.07 mm, f/2.92

- lens: US11467385B2/example-4
- source: US11467385B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 97.07
- f_number: 2.92
- half_field_deg: 12.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 97.07 mm
at f/2.92, with a half field of 12.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.79 | 5.74 | 1.91082 / 35.3 | element 1 |
| 2 | -307.571 | 1.62 | 1.53775 / 74.7 | element 2 |
| 3 | 38.33 | 1.9 | air |  |
| 4 | 53.851 | 7.31 | 1.43875 / 94.9 | element 3 |
| 5 | -93.659 | 0.07 | air |  |
| 6 | 59.55 | 7.1 | 1.43875 / 94.9 | element 4 |
| 7 | -44.235 | 0.95 | 2.00069 / 25.5 | element 5 |
| 8 | -164.661 | 0.1 | air |  |
| 9 | 43.409 | 4.59 | 1.497 / 81.5 | element 6 |
| 10 | -86.408 | 0.12 | air |  |
| 11 | -122.734 | 0.97 | 1.8515 / 40.8 | element 7 |
| 12 | 26.875 | 3.96 | air |  |
| 13 | -59.975 | 0.92 | 1.6968 / 55.5 | element 8 |
| 14 | 28.933 | 3.57 | 1.85896 / 22.7 | element 9 |
| 15 | 229.535 | 20.83 | air |  |
| 16 | infinity | 0.37 | air |  |
| 17 | infinity | 0.88 | air | stop |
| 18 | 5369.938 | 3.54 | 1.59282 / 68.6 | element 10 |
| 19 | -56.682 | 33.88 | air |  |
| 20 | 87.558 | 4.96 | 1.43875 / 94.9 | element 11 |
| 21 | -53.346 | -0.05 | air |  |
| 22 | 40.433 | 6.61 | 1.43875 / 94.9 | element 12 |
| 23 | -47.075 | 1.19 | 1.738 / 32.3 | element 13 |
| 24 | -111.19 | 0.22 | air |  |
| 25 | 28.369 | 1.81 | 1.757 / 47.8 | element 14 |
| 26 | 20.367 | 2.87 | air |  |
| 27 | 33.781 | 4.65 | 1.6727 / 32.1 | element 15 |
| 28 | -887.252 | 2.88 | 2.00069 / 25.5 | element 16 |
| 29 | 40.642 | 3.91 | air |  |
| 30 | -48.362 | 6.01 | 2.00069 / 25.5 | element 17 |
| 31 | -34.69 | 2.5 | 1.51823 / 58.9 | element 18 |
| 32 | -172.798 | 8.5 | air |  |
| 33 | -38.708 | 1.33 | 1.72916 / 54.7 | element 19 |
| 34 | 73.913 | 0.18 | air |  |
| 35 | 46.44 | 5.51 | 1.85478 / 24.8 | element 20 |
| 36 | 320.7 | 25 | air |  |
| 37 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 38 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 97.07 | mm | 0.388 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.37 | mm | 0.105 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.56 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
