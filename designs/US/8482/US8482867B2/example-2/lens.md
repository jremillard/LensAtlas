# Camera lens, 9 elements, 44.78 mm, f/1.84

- lens: US8482867B2/example-2
- source: US8482867B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.78
- f_number: 1.84
- half_field_deg: 14.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 9 elements with spherical surfaces only. The focal length
is 44.78 mm at f/1.84, with a half field of 14.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.035 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.872 | 3.96 | 1.816 / 46.62 | element 1 |
| 2 | -590.823 | 0.1 | air |  |
| 3 | 21.656 | 3.5 | 1.60311 / 60.64 | element 2 |
| 4 | 35.232 | 2.46 | air |  |
| 5 | 140.222 | 1 | 1.64769 / 33.79 | element 3 |
| 6 | 17.832 | 5.47 | air |  |
| 7 | -22.616 | 1 | 1.58144 / 40.75 | element 4 |
| 8 | 89.969 | 2.05 | air |  |
| 9 | infinity | 2.01 | air | stop |
| 10 | -178.438 | 3.03 | 1.7725 / 49.6 | element 5 |
| 11 | -25.617 | 3.73 | air |  |
| 12 | 22.919 | 3.5 | 1.4565 / 90.27 | element 6 |
| 13 | 328.581 | 11.88 | air |  |
| 14 | -127.951 | 3.2 | 1.8 / 29.84 | element 7 |
| 15 | 67.776 | 3.43 | 1.7725 / 49.6 | element 8 |
| 16 | -34.18 | 6.45 | air |  |
| 17 | -16.934 | 1 | 1.51742 / 52.43 | element 9 |
| 18 | -33.85 | 8.99 | air |  |
| 19 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.85 | air |  |
| 21 | infinity | 0.82 | 1.54424 / 70.86 |  |
| 22 | infinity | 0.76 | 1.513 / 61.08 |  |
| 23 | infinity | 1.08 | 1.54424 / 70.86 |  |
| 24 | infinity | 0.45 | air |  |
| 25 | infinity | 0.8 | 1.507 / 63.38 |  |
| 26 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.78 | mm | 0.179 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.035 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
