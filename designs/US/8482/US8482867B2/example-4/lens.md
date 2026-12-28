# Camera lens, 8 elements, 46.81 mm, f/1.84

- lens: US8482867B2/example-4
- source: US8482867B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.81
- f_number: 1.84
- half_field_deg: 13.43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 8 elements with spherical surfaces only. The focal length
is 46.81 mm at f/1.84, with a half field of 13.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.425 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.959 | 2.27 | 1.816 / 46.62 | element 1 |
| 2 | -2188.347 | 0.1 | air |  |
| 3 | 44.474 | 4.55 | 1.59282 / 68.63 | element 2 |
| 4 | -56.489 | 1 | 1.80518 / 25.42 | element 3 |
| 5 | 278.334 | 1.65 | air |  |
| 6 | infinity | 1.38 | air | stop |
| 7 | 14.646 | 2.19 | 1.90366 / 31.32 | element 4 |
| 8 | 16.586 | 2.18 | air |  |
| 9 | 40.144 | 0.99 | 1.816 / 46.62 | element 5 |
| 10 | 15.23 | 21.38 | air |  |
| 11 | 91.406 | 2.27 | 1.7725 / 49.6 | element 6 |
| 12 | -62.593 | 0.2 | air |  |
| 13 | 24.43 | 4.297 | 1.59282 / 68.63 | element 7 |
| 14 | -70.331 | 3.18 | air |  |
| 15 | -47.825 | 1 | 1.5927 / 35.31 | element 8 |
| 16 | 20.749 | 8.99 | air |  |
| 17 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.85 | air |  |
| 19 | infinity | 0.82 | 1.54424 / 70.86 |  |
| 20 | infinity | 0.76 | 1.513 / 61.08 |  |
| 21 | infinity | 1.08 | 1.54424 / 70.86 |  |
| 22 | infinity | 0.45 | air |  |
| 23 | infinity | 0.8 | 1.507 / 63.38 |  |
| 24 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.81 | mm | 0.187 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.425 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
