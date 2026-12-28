# Camera lens, 16 elements, 20 mm, f/2.7

- lens: US9001429B2/example-4
- source: US9001429B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.7
- half_field_deg: 38.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Optical system for projection and
projection-type display apparatus". It has 16 elements with spherical surfaces only. The focal
length is 20 mm at f/2.7, with a half field of 38.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.9313 | 5.8 | 1.80518 / 25.42 | element 1 |
| 2 | 58.5983 | 11.0164 | air |  |
| 3 | 78.0949 | 17.5418 | 1.62004 / 36.26 | element 2 |
| 4 | 658.6329 | 0.686 | air |  |
| 5 | 61.0537 | 5.2 | 1.7725 / 49.6 | element 3 |
| 6 | 34.3981 | 9.7167 | air |  |
| 7 | 88.5707 | 4.2 | 1.7725 / 49.6 | element 4 |
| 8 | 38.3585 | 8.9521 | air |  |
| 9 | -458.1835 | 4 | 1.7725 / 49.6 | element 5 |
| 10 | 56.0705 | 19.526 | air |  |
| 11 | 213.8746 | 16.8717 | 1.62041 / 60.29 | element 6 |
| 12 | -31.0021 | 3.9 | 1.53172 / 48.84 | element 7 |
| 13 | 51.924 | 18.5109 | air |  |
| 14 | 93.6387 | 3.4 | 1.80518 / 25.42 | element 8 |
| 15 | 40.5256 | 17.9222 | 1.801 / 34.97 | element 9 |
| 16 | -91.0044 | 10.9951 | air |  |
| 17 | 47.8009 | 3.6 | 1.48749 / 70.23 | element 10 |
| 18 | 31.9554 | 35.3672 | air |  |
| 19 | infinity | 31.5855 | air | stop |
| 20 | 62.0659 | 16.5785 | 1.43875 / 94.93 | element 11 |
| 21 | -73.3 | 7.2554 | air |  |
| 22 | 100.7173 | 3.2 | 1.7432 / 49.34 | element 12 |
| 23 | 30.5171 | 15.1428 | 1.497 / 81.54 | element 13 |
| 24 | -77.3912 | 3.9024 | air |  |
| 25 | -43.0001 | 2.9 | 1.744 / 44.78 | element 14 |
| 26 | 37.0225 | 13.0949 | 1.497 / 81.54 | element 15 |
| 27 | -77.4564 | 0.3074 | air |  |
| 28 | 55.641 | 14.0337 | 1.497 / 81.54 | element 16 |
| 29 | -64.2454 | 40.135764 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.15 deg | 15.6 | mm | 0.312 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- The half field is not printed; 38.15° is derived by ray trace from the printed image circle
  diameter of 31.20 mm.
